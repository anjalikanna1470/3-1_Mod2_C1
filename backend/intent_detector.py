import re


INTENT_RULES = {

    "greeting": [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
    ],

    "order_status": [
        "where is my order",
        "track my order",
        "order status",
        "track order",
        "order tracking",
        "delivery status",
        "when will my order arrive",
        "when will my package arrive",
        "package tracking",
    ],

    "refund": [
        "refund",
        "money back",
        "get my money back",
        "refund status",
        "return my money",
        "want a refund",
    ],

    "cancellation": [
        "cancel order",
        "cancel my order",
        "cancel purchase",
        "want to cancel",
        "cancellation",
    ],

    "payment": [
        "payment failed",
        "payment issue",
        "payment problem",
        "card declined",
        "card payment",
        "charged twice",
        "wrong charge",
        "billing",
        "invoice",
        "payment",
    ],

    "shipping": [
        "shipping",
        "delivery",
        "shipping fee",
        "delivery fee",
        "delivery time",
        "ship to",
        "shipping address",
        "delivery address",
    ],

    "product_info": [
        "product details",
        "product information",
        "product features",
        "features",
        "specification",
        "specifications",
        "available product",
        "product available",
        "in stock",
        "price of",
        "how much is",
        "product price",
    ],

    "account": [
        "login",
        "log in",
        "sign in",
        "password",
        "forgot password",
        "account",
        "register",
        "create account",
        "username",
    ],

    "technical_support": [
        "not working",
        "app crash",
        "app crashed",
        "error",
        "bug",
        "technical issue",
        "technical problem",
        "website problem",
        "cannot open",
        "can't open",
        "application problem",
    ],

    "contact_agent": [
        "human agent",
        "live agent",
        "customer care",
        "customer service",
        "talk to an agent",
        "contact support",
        "speak to someone",
        "real person",
    ],

    "thanks": [
        "thank you",
        "thanks",
        "thank you so much",
        "thanks a lot",
    ],

    "goodbye": [
        "bye",
        "goodbye",
        "see you",
        "that's all",
        "good night",
    ],
}


INTENT_RESPONSES = {

    "greeting":
        "Greet the customer and ask how you can help.",

    "order_status":
        "Help the customer with order tracking. Ask for the order number if needed.",

    "refund":
        "Help with refund requests. Ask for the order number and relevant details.",

    "cancellation":
        "Help with cancellation. Ask for the order number and explain that cancellation depends on order status.",

    "payment":
        "Help with payment and billing problems such as failed payments, duplicate charges, or incorrect charges.",

    "shipping":
        "Help with shipping, delivery time, shipping fees, and delivery address questions.",

    "product_info":
        "Help with product details, features, specifications, availability, and price questions.",

    "account":
        "Help with login, password reset, registration, and account-related issues.",

    "technical_support":
        "Help troubleshoot application or website errors and technical problems.",

    "contact_agent":
        "Help route the customer to a human customer support agent.",

    "thanks":
        "Respond politely and ask if the customer needs anything else.",

    "goodbye":
        "End the conversation politely.",
}


def normalize(text: str) -> str:

    text = text.lower().strip()

    text = re.sub(
        r"[^a-z0-9\s?']",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text


def detect_intent(
        message: str
) -> tuple[str, float]:

    text = normalize(message)

    if not text:
        return "fallback", 0.0

    scores = {}

    for intent, keywords in INTENT_RULES.items():

        score = 0

        for keyword in keywords:

            if keyword in text:

                if " " in keyword:
                    score += 2
                else:
                    score += 1

        if score > 0:
            scores[intent] = score

    if not scores:
        return "fallback", 0.0

    intent, score = max(
        scores.items(),
        key=lambda item: item[1]
    )

    confidence = min(
        0.99,
        0.50 + score * 0.10
    )

    return (
        intent,
        round(confidence, 2)
    )


def get_intent_guidance(
        intent: str
) -> str:

    return INTENT_RESPONSES.get(
        intent,
        ""
    )