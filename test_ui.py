import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        # Set viewport size to ensure elements are visible
        context = await browser.new_context(
            viewport={'width': 1280, 'height': 800},
            record_video_dir="/home/jules/verification/videos/"
        )
        page = await context.new_page()

        # Mock API responses so the UI has elements to interact with
        await page.route("**/v3/health", lambda route: route.fulfill(status=200, json={"status": "ok"}))
        await page.route("**/v3/workspaces/list*", lambda route: route.fulfill(status=200, json={"items": [{"id": "ws_1", "created_at": "2024-01-01T00:00:00Z"}]}))
        
        # We need mock data for conclusions and sessions
        await page.route("**/v3/workspaces/ws_1/peers/list", lambda route: route.fulfill(status=200, json={"items": []}))
        await page.route("**/v3/workspaces/ws_1/conclusions/list?size=1", lambda route: route.fulfill(status=200, json={"items": [], "total": 0}))
        await page.route("**/v3/workspaces/ws_1/sessions/list?size=100", lambda route: route.fulfill(status=200, json={"items": []}))
        
        # When conclusions tab loads
        await page.route("**/v3/workspaces/ws_1/conclusions/list*", lambda route: route.fulfill(status=200, json={
            "items": [
                {
                    "id": "c1",
                    "created_at": "2024-01-01T00:00:00Z",
                    "content": "This is a very very long conclusion that should be truncated normally but will be expanded when we click on it. Let's make it longer so the UI adds the click to expand hint. The quick brown fox jumps over the lazy dog. Sphinx of black quartz judge my vow. Lorem ipsum dolor sit amet."
                }
            ],
            "total": 1
        }))
        
        # When sessions tab loads
        await page.route("**/v3/workspaces/ws_1/sessions/list*", lambda route: route.fulfill(status=200, json={
            "items": [
                {
                    "id": "s1",
                    "created_at": "2024-01-01T00:00:00Z",
                    "peer_id": "tarik",
                    "summaries": {
                        "short_summary": {
                            "content": "Session short summary here.",
                            "created_at": "2024-01-01T00:00:00Z"
                        }
                    }
                }
            ],
            "total": 1
        }))

        # Modal details
        await page.route("**/v3/workspaces/ws_1/sessions/s1", lambda route: route.fulfill(status=200, json={
            "id": "s1",
            "created_at": "2024-01-01T00:00:00Z",
            "summaries": {"long_summary": {"content": "Long summary here"}}
        }))
        await page.route("**/v3/workspaces/ws_1/sessions/s1/messages/list*", lambda route: route.fulfill(status=200, json={"items": [], "total": 0}))

        print("Navigating to index...")
        await page.goto("http://localhost:8080", wait_until="networkidle")

        # 1. Test Conclusion Expansion
        print("Switching to Conclusions tab...")
        await page.click("button[data-tab='conclusions']")
        await page.wait_for_selector(".conclusion-card.expandable")
        
        print("Clicking conclusion card to expand...")
        await page.click(".conclusion-card.expandable")
        await page.wait_for_timeout(500) # give UI a moment
        
        is_expanded = await page.evaluate("document.querySelector('.conclusion-card.expandable').getAttribute('data-expanded')")
        print(f"Conclusion expanded: {is_expanded}")
        await page.screenshot(path="/home/jules/verification/screenshots/conclusions_expanded.png")

        # 2. Test Session Modal
        print("Switching to Sessions tab...")
        await page.click("button[data-tab='sessions']")
        await page.wait_for_selector(".session-card")
        
        print("Clicking session card to open modal...")
        await page.click(".session-card")
        await page.wait_for_selector("#session-modal-overlay[style*='display: flex']")
        await page.screenshot(path="/home/jules/verification/screenshots/session_modal_opened.png")
        
        # Close modal
        print("Closing modal...")
        await page.click("#modal-close-btn")
        await page.wait_for_selector("#session-modal-overlay[style*='display: none']")

        # 3. Test Observations Timeline (which opens Session Modal)
        print("Switching to Observations tab...")
        await page.click("button[data-tab='observations']")
        await page.wait_for_selector(".timeline-item-session")
        
        print("Clicking timeline item to open modal...")
        await page.click(".timeline-item-session")
        await page.wait_for_selector("#session-modal-overlay[style*='display: flex']")
        await page.screenshot(path="/home/jules/verification/screenshots/timeline_modal_opened.png")

        print("Done!")
        await context.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
