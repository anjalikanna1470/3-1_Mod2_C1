from intent_detector import detect_intent


TEST_CASES = {

    "hello":
        "greeting",

    "where is my order":
        "order_status",

    "I want a refund":
        "refund",

    "cancel my order":
        "cancellation",

    "my card payment failed":
        "payment",

    "how much is shipping":
        "shipping",

    "tell me the product features":
        "product_info",

    "I forgot my password":
        "account",

    "the app is not working":
        "technical_support",

    "I want to talk to a human agent":
        "contact_agent",

    "thank you":
        "thanks",

    "bye":
        "goodbye",

    "what is the weather":
        "fallback",
}


def run_tests():

    passed = 0

    total = len(TEST_CASES)

    print(
        "\nIntent Detection Tests\n"
    )

    for message, expected in TEST_CASES.items():

        detected, confidence = (
            detect_intent(message)
        )

        if detected == expected:

            result = "PASS"

            passed += 1

        else:

            result = "FAIL"

        print(

            f"[{result}] "
            f"{message} -> "
            f"{detected} "
            f"(confidence={confidence})"
        )

    print()

    print(
        f"Passed: {passed}/{total}"
    )

    return passed == total


if __name__ == "__main__":

    success = run_tests()

    if not success:

        raise SystemExit(1)