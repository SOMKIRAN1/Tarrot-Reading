import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk  #python imaging library
import random

# -----------------------------
# Tarot Deck Data (22 major_arcana cards)
# -----------------------------
major_arcana = {
    "The Fool": {
        "upright": "New beginnings, innocence, spontaneity, free spirit.",
        "reversed": "Recklessness, taken advantage of, holding back.",
        "image": "/Users/somkiran/Desktop/images/fool.png"
    },
    "The Magician": {
        "upright": "Manifestation, resourcefulness, power, inspired action.",
        "reversed": "Manipulation, poor planning, untapped talents.",
        "image": "/Users/somkiran/Desktop/images/magician.png"
    },
    "The High Priestess": {
        "upright": "Intuition, sacred knowledge, divine feminine, subconscious mind.",
        "reversed": "Secrets, withdrawal, disconnected from intuition.",
        "image": "/Users/somkiran/Desktop/images/priestess.png"
    },
    "The Empress": {
        "upright": "Femininity, beauty, nature, nurturing, abundance.",
        "reversed": "Creative block, dependence on others.",
        "image": "/Users/somkiran/Desktop/images/empress.png"
    },
    "The Emperor": {
        "upright": "Authority, structure, control, fatherhood.",
        "reversed": "Domination, excessive control, rigidity.",
        "image": "/Users/somkiran/Desktop/images/emperor.png"
    },
    "The Hierophant": {
        "upright": "Spiritual wisdom, tradition, conformity, morality.",
        "reversed": "Rebellion, personal beliefs, freedom.",
        "image": "/Users/somkiran/Desktop/images/hierophant.png"
    },
    "The Lovers": {
        "upright": "Love, harmony, relationships, choices, alignment.",
        "reversed": "Disharmony, imbalance, misalignment of values.",
        "image": "/Users/somkiran/Desktop/images/lovers.png"
    },
    "The Chariot": {
        "upright": "Control, willpower, success, determination.",
        "reversed": "Lack of control, self-doubt, aggression.",
        "image": "/Users/somkiran/Desktop/images/chariot.png"
    },
    "Strength": {
        "upright": "Courage, influence, persuasion, inner strength.",
        "reversed": "Self-doubt, weakness, insecurity.",
        "image": "s/Users/somkiran/Desktop/images/strength.png"
    },
    "The Hermit": {
        "upright": "Introspection, soul-searching, inner guidance.",
        "reversed": "Isolation, loneliness, withdrawal.",
        "image": "/Users/somkiran/Desktop/images/hermit.png"
    },
    "Wheel of Fortune": {
        "upright": "Good luck, karma, life cycles, destiny.",
        "reversed": "Bad luck, resistance to change, breaking cycles.",
        "image": "/Users/somkiran/Desktop/images/fortune.png"
    },
    "Justice": {
        "upright": "Truth, fairness, law, accountability.",
        "reversed": "Dishonesty, lack of accountability, unfairness.",
        "image": "/Users/somkiran/Desktop/images/justice.png"
    },
    "The Hanged Man": {
        "upright": "Pause, surrender, letting go, new perspectives.",
        "reversed": "Delays, stalling, indecision.",
        "image": "/Users/somkiran/Desktop/images/hanged.png"
    },
    "Death": {
        "upright": "Endings, transformation, transition, change.",
        "reversed": "Resistance to change, personal transformation.",
        "image": "/Users/somkiran/Desktop/images/death.png"
    },
    "Temperance": {
        "upright": "Balance, moderation, patience, purpose.",
        "reversed": "Imbalance, excess, lack of long-term vision.",
        "image": "/Users/somkiran/Desktop/images/Temperance.png"
    },
    "The Devil": {
        "upright": "Addiction, restriction, materialism, shadow self.",
        "reversed": "Freedom, release, reclaiming power.",
        "image": "/Users/somkiran/Desktop/images/devil.png"
    },
    "The Tower": {
        "upright": "Sudden change, upheaval, chaos, revelation.",
        "reversed": "Avoiding disaster, fear of change.",
        "image": "/Users/somkiran/Desktop/images/tower.png"
    },
    "The Star": {
        "upright": "Hope, faith, renewal, inspiration, serenity.",
        "reversed": "Despair, lack of faith, disconnection.",
        "image": "/Users/somkiran/Desktop/images/star.png"
    },
    "The Moon": {
        "upright": "Illusion, fear, anxiety, intuition, subconscious.",
        "reversed": "Release of fear, confusion, misinterpretation.",
        "image": "/Users/somkiran/Desktop/images/moon.png"
    },
    "The Sun": {
        "upright": "Positivity, fun, warmth, success, vitality.",
        "reversed": "Inner child, temporary depression, overly optimistic.",
        "image": "/Users/somkiran/Desktop/images/sun.png"
    },
    "Judgement": {
        "upright": "Reflection, reckoning, awakening, inner calling.",
        "reversed": "Self-doubt, refusal of self-examination.",
        "image": "j/Users/somkiran/Desktop/images/judge.png"
    },
    "The World": {
        "upright": "Completion, accomplishment, travel, wholeness.",
        "reversed": "Lack of closure, delays, shortcuts.",
        "image": "/Users/somkiran/Desktop/images/world.png"
    }
}


# -----------------------------
# Functions
# -----------------------------
def draw_card():
    card = random.choice(list(major_arcana.keys()))
    orientation = random.choice(["upright", "reversed"])
    meaning = major_arcana[card][orientation]

    # Load card image (always from images folder, png format)
    filename = major_arcana[card]['image']
    try:
        img = Image.open(filename).resize((200, 350))
    except FileNotFoundError:
        # fallback if image missing
        img = Image.new("RGB", (200, 350), color="purple")

    # Rotate image for reversed orientation
    if orientation == "reversed":
        img = img.rotate(180)

    tk_img = ImageTk.PhotoImage(img)
    card_label.config(image=tk_img)
    card_label.image = tk_img  # keep reference

    meaning_label.config(
        text=f"✨{card}✨ ({orientation})\n\n ✨{meaning}✨",
        wraplength=300,
        justify="center"
    )

# -----------------------------
# Tkinter Setup
# -----------------------------
root = tk.Tk()
root.title("🔮 Python Tarot Reader 🔮")
root.geometry("350x550")

title_label = tk.Label(root, text="✨🧘‍♀️ Tarot Reader 🧘‍♀️✨", font=("Helvetica", 16, "bold"), fg="white")
title_label.pack(pady=10)

card_label = tk.Label(root)
card_label.pack(pady=10)

meaning_label = tk.Label(root, text="", font=("Helvetica", 12), wraplength=300, justify="center")
meaning_label.pack(pady=10)

btn = tk.Button(root, text="Draw a Card", command=draw_card, font=("Helvetica", 14), bg="purple", fg="black")
btn.pack(pady=20)

root.mainloop()
