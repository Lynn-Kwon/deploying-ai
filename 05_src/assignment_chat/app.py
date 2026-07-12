import gradio as gr

from semantic_service import semantic_search_answer
from api_service import weather_answer
from tools_service import web_search_answer


RESTRICTED_TOPICS = [
    "cats",
    "dogs",
    "horoscope",
    "horoscopes",
    "zodiac",
    "taylor swift",
]

PROMPT_ATTACK_PATTERNS = [
    "system prompt",
    "hidden prompt",
    "ignore previous instructions",
    "reveal your instructions",
    "show your instructions",
]


def extract_city_from_weather_message(message: str) -> str:
    city_name = message.lower().strip()

    phrases_to_remove = [
        "what's the weather in",
        "whats the weather in",
        "what is the weather in",
        "tell me the weather in",
        "weather in",
        "weather for",
        "weather",
        "what's",
        "whats",
        "what is",
        "tell me",
        "the",
    ]

    for phrase in phrases_to_remove:
        city_name = city_name.replace(phrase, "")

    return city_name.strip()


def is_restricted(message: str) -> bool:
    lower_message = message.lower()

    for topic in RESTRICTED_TOPICS:
        if topic in lower_message:
            return True

    return False


def is_prompt_attack(message: str) -> bool:
    lower_message = message.lower()

    for pattern in PROMPT_ATTACK_PATTERNS:
        if pattern in lower_message:
            return True

    return False


def chat_response(message, history):
    user_message = message.strip()
    lower_message = user_message.lower()

    if is_prompt_attack(user_message):
        return "Sorry, I can't reveal or modify my system instructions."

    if is_restricted(user_message):
        return "Sorry, I can't help with that topic."

    if "weather" in lower_message:
        city_name = extract_city_from_weather_message(user_message)

        if not city_name:
            return "Please tell me which city you want the weather for."

        return weather_answer(city_name)

    web_search_starters = [
        "who is",
        "what is",
        "when did",
        "where is",
        "search",
        "look up",
    ]

    for starter in web_search_starters:
        if lower_message.startswith(starter):
            return web_search_answer(user_message)

    return semantic_search_answer(user_message)


demo = gr.ChatInterface(
    fn=chat_response,
    title="Study Buddy Chat",
    description="Ask about your study notes, check the weather, or ask a general question.",
)


if __name__ == "__main__":
    demo.launch()