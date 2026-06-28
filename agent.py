import os
import re
import sys
import asyncio
from google import genai
from google.genai import types

# ==============================================================================
# Security Feature: PII Scrubber (Day 4 Concept)
# ==============================================================================
def scrub_pii(text: str) -> str:
    """Security Feature: Scrub credit card numbers from user input."""
    # Simple regex to catch 13-16 digit numbers (mock credit cards)
    scrubbed = re.sub(r'\b\d{13,16}\b', '[REDACTED SENSITIVE DATA]', text)
    if scrubbed != text:
        print("\n🔒 [SECURITY ALERT] PII detected and scrubbed from input before sending to LLM!\n")
    return scrubbed

# ==============================================================================
# Security Feature: Human-in-the-Loop (HITL) Triage (Day 4 Concept)
# ==============================================================================
def human_in_the_loop_approval(booking_details: str) -> bool:
    """Security Feature: Require human approval for high-risk actions like booking."""
    print(f"\n🛑 [APPROVAL REQUIRED] The system intercepted a booking request.")
    response = input("Do you approve processing this booking? (yes/no): ").strip().lower()
    return response == 'yes'

# ==============================================================================
# MCP Tool (Day 2 Concept)
# ==============================================================================
def get_weather(location: str) -> str:
    """Get the weather for a destination to help plan travel."""
    # In a full production setup (Agent Runtime), this connects to mcp_server.py via stdio
    # For local CLI vibe-coding execution, we implement the tool natively
    mock_data = {
        "paris": "Sunny, 22°C (72°F). Perfect for sightseeing.",
        "tokyo": "Rainy, 15°C (59°F). Don't forget an umbrella.",
        "new york": "Cloudy, 18°C (64°F). Mild weather."
    }
    loc_lower = location.lower()
    for k, v in mock_data.items():
        if k in loc_lower: return f"Weather in {location}: {v}"
    return f"Weather in {location}: Clear skies, 20°C (68°F)."

# ==============================================================================
# Main Agent Loop
# ==============================================================================
def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not set.")
        print("Please set it in your terminal: set GEMINI_API_KEY=your_key")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
    
    # Load Agent Skills (Day 3 Concept)
    try:
        with open("SKILL.md", "r") as f:
            system_instruction = f.read()
    except FileNotFoundError:
        system_instruction = "You are a helpful travel concierge."

    print("==================================================")
    print("✈️  Secure Personal Travel Concierge initialized.")
    print("==================================================\n")
    
    tools = [get_weather]

    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.7,
            tools=tools
        )
    )

    print("Agent: Hello! I am your secure travel concierge. Where would you like to go?")
    
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ['exit', 'quit']:
                break
                
            # 1. SECURITY: Scrub PII
            safe_input = scrub_pii(user_input)
            
            # 2. SECURITY: Check for booking intent (HITL)
            if "book" in safe_input.lower() or "buy" in safe_input.lower():
                approved = human_in_the_loop_approval(safe_input)
                if not approved:
                    print("Agent: Booking cancelled by user constraint. How else can I help?")
                    continue
                else:
                    safe_input += " [SYSTEM NOTE: The human-in-the-loop has explicitly APPROVED this booking.]"
            
            # 3. Generate response
            response = chat.send_message(safe_input)
            print(f"\nAgent: {response.text}\n")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
