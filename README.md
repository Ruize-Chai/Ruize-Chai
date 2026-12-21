<img src="./assets/header-1ea4dc13.svg" width="100%" alt="Ruize Chai — You can also call me Louis. I live in Wuhan, China.">

```python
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
            "Physics": ("Classical mechanics", "Waves"),
            "Mathematics": ("Probability", "Geometry"),
            "Astronomy": ("Orbital dynamics", "N-body systems"),
        },
        "engineering": {
            "Robotics": ("Drones", "Embodied AI"),
            "Scientific Computing": ("Simulation", "Numerics"),
        },
        "humanities": {
            "History": ("Wessex", "Sengoku Japan", "Ming China"),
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
```
