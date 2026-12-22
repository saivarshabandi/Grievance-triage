"""Synthetic electricity-consumer complaints. No real consumer data is used."""
import random

TEMPLATES = {
    "Billing": ["my bill amount is very high this month", "wrong units shown in my electricity bill",
                "I paid the bill but it still shows as due", "bill has extra charges I do not understand",
                "meter reading in the bill does not match my meter"],
    "Power outage": ["there is no power supply since morning", "frequent power cuts in our street",
                     "current has been gone for three hours", "whole colony is without electricity",
                     "power goes off every evening"],
    "Voltage": ["voltage is very low and the fan runs slowly", "high voltage damaged my television",
                "lights keep flickering all night", "voltage fluctuation is spoiling appliances",
                "motor does not start because of low voltage"],
    "Meter": ["my meter is not working", "smart meter display is blank", "meter is running very fast",
              "please replace the burnt meter", "meter box seal is broken"],
    "New connection": ["new connection application is pending for weeks", "when will my house get a connection",
                       "I applied for additional load but no response", "request to change name on the service",
                       "reconnection not done after payment"],
    "Safety": ["a live wire has fallen on the road", "transformer is sparking dangerously",
               "electric pole is leaning and may fall", "cable is hanging low near the school",
               "smoke coming from the transformer"],
}
OPENERS = ["", "sir ", "please help, ", "complaint: ", "kindly note that "]
ENDINGS = ["", " please resolve", " in our area", " since last week", " urgently"]

def generate(per_template=8, seed=42):
    rng = random.Random(seed)
    return [(rng.choice(OPENERS) + t + rng.choice(ENDINGS), label, t)
            for label, ts in TEMPLATES.items() for t in ts for _ in range(per_template)]
