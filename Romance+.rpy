init -990 python in fae_extras:
    Extras(
        name="Romance+",
        creator="B0n3M4rr0w",
        description="new romance dialogue (please help me I suck at coding)."
    )


init 5 python:

    chatReg(
        Chat(
            persistent._chat_db,
            label="i_love_you",
            unlocked=True,
            prompt=__("I love you!"),
            random=False,
            category=[__("Romance")]
        ),
        chat_group=CHAT_GROUP_NORMAL
    )

label i_love_you:
    s ebaacea "Ehehe, I love you too, [player]!"
    return


init 5 python:

    chatReg(
        Chat(
            persistent._chat_db,
            label="kiss",
            unlocked=True,
            prompt=__("Can we kiss?"),
            random=False,
            category=[__("Romance")]
        ),
        chat_group=CHAT_GROUP_NORMAL
    )

label kiss:
    s bbegmoaj "E-Eh?!"
    s bbegacaj "[player] I don't know..."
    s abhhkca "Hmm."
    s abhecqa "Okay fine-"
    s ebaacea "Mwah!"
    return


init 5 python:

    chatReg(
        Chat(
            persistent._chat_db,
            label="pretty",
            unlocked=True,
            prompt=__("You're pretty!"),
            random=False,
            category=[__("Romance")]
        ),
        chat_group=CHAT_GROUP_NORMAL
    )

label pretty:
    s abgcnoa "Awh~ Thank you [player]!"
    s abhecqa "You look good too!"
    return


init 5 python:

    chatReg(
        Chat(
            persistent._chat_db,
            label="eyes",
            unlocked=True,
            prompt=__("Your eyes are pretty!"),
            random=False,
            category=[__("Romance")]
        ),
        chat_group=CHAT_GROUP_NORMAL
    )

label eyes:
    s ebaacea "Aw, thank you [player]!"
    s abhhkca "I wonder..."

    menu:
        s "What color are your eyes?"

        "Blue":
            s ebaacea "Ooh, just like mine! Ehehe, that makes us match!"

        "Brown":
            s ebaacea "Warm brown eyes are so comforting to look into~"

        "Green":
            s ebaacea "Green eyes are super pretty and rare! Lucky!"

        "Hazel":
            s ebaacea "Ooh, hazel is so cool! They look different depending on the light!"

        "Other / Something else":
            s ebaacea "I bet they look amazing no matter what color they are!"

    pause 1.5
    s abaaaoa "I wish I could look into them right now..."
    return