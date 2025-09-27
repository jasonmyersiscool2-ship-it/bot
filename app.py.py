import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from tkinter import Tk, Label, Entry, Button

def launch_bot(game_code, name):
    driver = webdriver.Chrome()  # Or use a custom path if needed
    driver.get("https://www.gimkit.com/join")

    try:
        # Enter game code
        time.sleep(2)
        code_input = driver.find_element(By.CSS_SELECTOR, 'input[placeholder="Game Code"]')
        code_input.send_keys(game_code)

        # Click Join
        join_btn = driver.find_element(By.XPATH, '//span[text()="Join"]/ancestor::div[@class="sc-kvnevz RXAhF"]')
        join_btn.click()

        # Wait and enter name
        time.sleep(2)
        name_input = driver.find_element(By.ID, "player-name-input")
        name_input.send_keys(name)

        # Final Join
        final_join = driver.find_element(By.ID, "join-game-button")
        final_join.click()

        # Driver stays open
    except Exception as e:
        print(f"Error: {e}")

def run_bots():
    game_code = code_entry.get()
    name = name_entry.get()
    amount = int(amount_entry.get())

    for i in range(amount):
        bot_name = f"{name}_{i+1}"
        threading.Thread(target=launch_bot, args=(game_code, bot_name)).start()

# UI Setup
app = Tk()
app.title("Gimkit Bot Spawner")

Label(app, text="Game Code").grid(row=0)
Label(app, text="Bot Name").grid(row=1)
Label(app, text="Bot Amount").grid(row=2)

code_entry = Entry(app)
name_entry = Entry(app)
amount_entry = Entry(app)

code_entry.grid(row=0, column=1)
name_entry.grid(row=1, column=1)
amount_entry.grid(row=2, column=1)

Button(app, text="Run", command=run_bots).grid(row=3, columnspan=2)

app.mainloop()