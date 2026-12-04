
ALLOWED_SPEAKERS = {"agent", "customer"}


def validate_conversation(conversation):

    if not isinstance(conversation, dict):
        raise ValueError("Conversation must be a dictionary")

    conversation_id = conversation.get("conversation_id")

    if not isinstance(conversation_id, str) or not conversation_id.strip():
        raise ValueError("Missing or invalid conversation ID")

    messages = conversation.get("messages")

    if not isinstance(messages, list) or not messages:
        raise ValueError("Messages must be a non-empty list")

    validated_messages = []

    for index, message in enumerate(messages):

        if not isinstance(message, dict):
            raise ValueError(f"Message {index} must be a dictionary")

        speaker = message.get("speaker")
        text = message.get("text")

        if not isinstance(speaker, str):
            raise ValueError(f"Invalid speaker in message {index}")

        speaker = speaker.strip().lower()

        if speaker not in ALLOWED_SPEAKERS:
            raise ValueError(f"Unknown speaker in message {index}")

        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Invalid text in message {index}")

        validated_messages.append({
            "speaker": speaker,
            "text": text.strip()
        })

    return {
        "conversation_id": conversation_id.strip(),
        "messages": validated_messages
    }
