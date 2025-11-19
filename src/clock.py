import time 
from threading import Thread,Lock
from hal import hal_lcd as lcd

lcd = lcd.lcd() #init lcd
lcd.lcd_clear()
lcd_lock = Lock()

def show_time():
    while(1):
        local_time = time.localtime() # get struct_time 
        time_string = time.strftime("%H:%M:%S", local_time)
        date_string = time.strftime("%Y:%m:%d", local_time)
        with lcd_lock:
            lcd.lcd_display_string(time_string,1)
            lcd.lcd_display_string(date_string,2)
        
        time.sleep(1)

def show_colon():
    show = True
    while(1):
        colon = ":" if show else " "
        with lcd_lock:
            lcd.lcd_display_string(colon,1,2)   
            lcd.lcd_display_string(colon,1,5) 
            lcd.lcd_display_string(colon,2,4) 
            lcd.lcd_display_string(colon,2,7)    
        show = not show 
        time.sleep(1)
            

def main():
    t1 = Thread(target=show_time)
    t2 = Thread(target=show_colon)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
   
    

if __name__ == "__main__":
    main()