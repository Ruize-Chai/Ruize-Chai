class Ruize_Chai:
    """Undergraduate at HUST in Wuhan, China."""

    languages = ("Chinese", "English", "French", "Japanese")
    tools = ("C++", "Python", "MATLAB")

    research = (
        "Machine learning under distribution shift",
        "Fault diagnosis in rotating machinery",
        "Vision-language models for robotics",
    )

    interests = {
        "science": {
            "Physics": ("Classical mechanics", "Waves", "QFT", "GR"),
            "Mathematics": ("Probability", "Geometry"),
            "Astronomy": ("Orbital dynamics", "N-body systems"),
        },
        "engineering": {
            "Robotics": ("Drones", "Embodied AI", "ROS", "OpenCV"),
            "Scientific Computing": ("Simulation", "Numerics"),
        },
        "humanities": {
            "History": {
                "England": {
                    "Rise of Wessex", "Norman Conquest",
                    "Scientific & Industrial Revolution",
                },
                "Japan": {
                    "Asuka Period", "Nara Period", "Heian Period",
                    "Heike rule", "Kamakura Shogunate",
                    "Nanbokuchō Period", "Muromachi Shogunate",
                    "Sengoku Jidai", "Edo Shogunate",
                },
                "China": {
                    "Xia", "Shang", "Zhou", "Qin", "Han", "Xin",
                    "Cao Wei", "Shu Han", "Eastern Wu",
                    "Western Jin", "Eastern Jin", "Northern Wei",
                    "Sui", "Tang", "Wu Zhou",
                    "Liao", "Song", "Western Xia", "Jurchen Jin",
                    "Yuan", "Ming", "Qing",
                },
                "France": {
                    "Merovingians", "Carolingians", "Direct Capetians",
                    "House of Valois", "House of Bourbon",
                    "Louis XIV",
                    "French Revolution",
                    "House of Bonaparte", "House of Orléans",
                },
            },
            "Philosophy": ("Hume", "Causation"),
            "Literature": ("Tolstoy", "Chekhov"),
        },
        "creative": {
            "Game Development": ("Unity", "Minecraft mods"),
            "Worldbuilding": ("Fictional physics", "Civilizations"),
        },
        "languages": {
            "Linguistics": ("Grammar", "Writing systems"),
            "Foreign Languages": ("English", "French", "Japanese"),
        },
    }

    questions = {
        "machine learning": (
            "Can a model correct itself when it gets "
            "an entire batch wrong?"
        ),
        "waves": (
            "Why did the waves in that little channel "
            "near Tower Bridge keep growing and fading?"
        ),
        "minecraft": (
            "What would a semiconductor look like "
            "in the End?"
        ),
    }

    def ask(self, topic):
        return self.questions[topic.strip().lower()]
