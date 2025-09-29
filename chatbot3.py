import tkinter as tk
from tkinter import scrolledtext

# Car Data
car_data = {
    "Ferrari": {
        "price": "$250,000 – $350,000",
        "performance": "Top speed ~340 km/h, 0–100 km/h in ~2.9s",
        "features": "V8/V12 engines, race-bred aerodynamics, premium carbon-fiber",
        "reviews": "Iconic sports car – extreme performance with emotional driving."
    },
    "BMW": {
        "price": "$50,000 – $120,000",
        "performance": "Top speed ~250 km/h, 0–100 km/h in ~4–6s",
        "features": "Balanced dynamics, luxury interiors, advanced driver assist tech",
        "reviews": "Excellent balance of performance and daily comfort."
    },
    "Mercedes": {
        "price": "$60,000 – $150,000",
        "performance": "Varies by model, 0–100 km/h in 3.5–6s",
        "features": "AMG variants, luxury interiors, advanced safety tech",
        "reviews": "Premium experience with comfort and refinement."
    },
    "Rolls Royce": {
        "price": "$300,000 – $500,000+",
        "performance": "Electronically limited ~250 km/h, 0–100 km/h in ~5s",
        "features": "Handcrafted luxury, whisper-quiet cabins, bespoke options",
        "reviews": "The benchmark for ultra-luxury and exclusivity."
    },
    "Audi": {
        "price": "$45,000 – $140,000",
        "performance": "Strong performance across models, Quattro AWD",
        "features": "High-tech cabins, polished design, virtual cockpit",
        "reviews": "Technology-forward and well-engineered."
    },
    "McLaren": {
        "price": "$200,000 – $500,000",
        "performance": "Top speed ~320 km/h, 0–100 km/h in ~2.8s",
        "features": "Carbon fiber monocoque, track-focused aerodynamics",
        "reviews": "Extreme performance with racing DNA."
    },
    "Lamborghini": {
        "price": "$200,000 – $500,000",
        "performance": "Top speed ~330 km/h, 0–100 km/h in ~2.9s",
        "features": "V10/V12 engines, bold design, scissor doors (Aventador)",
        "reviews": "Aggressive styling with thrilling performance."
    },
    "Porsche": {
        "price": "$90,000 – $250,000",
        "performance": "0–100 km/h in 3–4s, top speed ~310 km/h",
        "features": "Iconic 911 lineup, rear-engine design, luxury + sport balance",
        "reviews": "Everyday usability with supercar performance."
    }
}


# Chatbot logic
def get_car_info(car_name):
    if car_name in car_data:
        data = car_data[car_name]
        return (f"Here are details about {car_name}:\n"
                f"Price: {data['price']}\n"
                f"Performance: {data['performance']}\n"
                f"Features: {data['features']}\n"
                f"Reviews: {data['reviews']}\n")
    return "Sorry, I don't have information on that."


# GUI
class CarAssistantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚗 Cars AI Assistant")
        self.root.geometry("650x600")
        self.root.config(bg="#2c3e50")

        # Chat window
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12),
                                                   bg="#ecf0f1", fg="#2c3e50")
        self.chat_area.place(x=20, y=20, width=610, height=350)
        self.chat_area.insert(tk.END, "Bot: 👋 Welcome to Cars AI Assistant!\nAsk me about Ferrari, BMW, Mercedes, etc.\n\n")
        self.chat_area.config(state=tk.DISABLED)

        # Input box
        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.place(x=20, y=390, width=450, height=40)

        # Send button
        self.send_button = tk.Button(root, text="Send 🚀", command=self.send_message,
                                     font=("Arial", 12, "bold"), bg="#8e44ad", fg="white")
        self.send_button.place(x=480, y=390, width=150, height=40)

        # Quick Buttons Frame
        button_frame = tk.Frame(root, bg="#2c3e50")
        button_frame.place(x=20, y=450, width=610, height=120)

        # Create quick buttons
        row, col = 0, 0
        for car in car_data.keys():
            btn = tk.Button(button_frame, text=car, command=lambda c=car: self.quick_reply(c),
                            font=("Arial", 11, "bold"), bg="#16a085", fg="white", relief="raised")
            btn.grid(row=row, column=col, padx=10, pady=10, sticky="ew")
            col += 1
            if col > 3:  # 4 buttons per row
                col = 0
                row += 1

    def send_message(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return

        # Show user message
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, f"You: {user_text}\n")

        # Bot response
        response = get_car_info(user_text.title())
        self.chat_area.insert(tk.END, f"Bot: {response}\n\n")
        self.chat_area.config(state=tk.DISABLED)

        # Auto-scroll
        self.chat_area.yview(tk.END)
        self.entry.delete(0, tk.END)

    def quick_reply(self, car_name):
        # Simulate user message
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, f"You: {car_name}\n")
        # Bot response
        response = get_car_info(car_name)
        self.chat_area.insert(tk.END, f"Bot: {response}\n\n")
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.yview(tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = CarAssistantApp(root)
    root.mainloop()
