from threading import Thread
from hal import hal_lcd as LCD
from hal import hal_keypad as keypad
from hal import hal_buzzer as buzzer
buzzer.init()
lcd = LCD.lcd()
lcd.lcd_clear()
password = []
index = 0
state = "Enter Pin: "
safe_disabled = False


def key_pressed(key):
    global index, password, state, safe_disabled
    if safe_disabled:
        return 
    password.append(key)
    print(password)
    state = state + "*"
    lcd.lcd_display_string(state, 2)
    if(len(password) >= 4):
        if(password == [1,2,3,4]):
            lcd.lcd_display_string("Safe Unlocked", 1)
            lcd.lcd_display_string("", 2)
            password.clear()
            state = "Enter Pin:"
        else:
            index = index + 1
            lcd.lcd_clear()
            lcd.lcd_display_string("Wrong pin", 1)
            lcd.lcd_display_string("",2)
            buzzer.turn_on_with_timer(1)
            password.clear()
            state = "Enter Pin:"
            if (index >= 3):
                lcd.lcd_clear()
                lcd.lcd_display_string("safe disabled", 1)
                safe_disabled = True
            else:
                lcd.lcd_display_string("Safe Lock", 1)
                lcd.lcd_display_string("Enter Pin:", 2)


def main():
    lcd = LCD.lcd()
    lcd.lcd_clear()

    lcd.lcd_display_string("Safe Lock", 1)
    lcd.lcd_display_string("Enter Pin:", 2)

    keypad.init(key_pressed)

    keypad_thread = Thread(target=keypad.get_key)
    keypad_thread.start()
    
if __name__ == "__main__":
    main()