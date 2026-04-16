import asyncio
from fastmcp import Client

async def run_analysis():

    # ✅ FIX: pass command as LIST, not string
    async with Client(["python", "promptserver.py"]) as client:

        print("Fetching Nike data...")
        nike_resp = await client.call_tool(
            "get_brand_prices",
            {"brand": "nike"}
        )

        print("Fetching Puma data...")
        puma_resp = await client.call_tool(
            "get_brand_prices",
            {"brand": "puma"}
        )

        # ✅ safer extraction (handles MCP response format)
        nike_data = (
            nike_resp.content[0].text
            if hasattr(nike_resp, "content")
            else nike_resp
        )

        puma_data = (
            puma_resp.content[0].text
            if hasattr(puma_resp, "content")
            else puma_resp
        )

        print("Generating prompt...")

        final_prompt = await client.get_prompt(
            "compare_brands_template",
            arguments={
                "brand_a": "Nike",
                "brand_b": "Puma",
                "data_a": nike_data,
                "data_b": puma_data
            }
        )

        # safer prompt extraction
        prompt_text = (
            final_prompt.messages
            if hasattr(final_prompt, "messages")
            else final_prompt
        )

        print("\n--- GENERATED PROMPT FOR THE AI ---")
        print(prompt_text)

if __name__ == "__main__":
    asyncio.run(run_analysis())