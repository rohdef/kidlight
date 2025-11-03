from gpiozero import LED

red1 = LED("GPIO4")
green1 = LED("GPIO23")
blue1 = LED("GPIO20")

red2 = LED("GPIO5")
green2 = LED("GPIO24")
blue2 = LED("GPIO21")

red3 = LED("GPIO6")
green3 = LED("GPIO25")
blue3 = LED("GPIO22")

def main(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+8 to toggle the breakpoint.

    red1.value = 0.7
    green1.value = 0.5
    blue1.value = 0

    red2.value = 0.9
    green2.value = 0.3
    blue2.value = 0

    red3.value = 0.5
    green3.value = 0
    blue3.value = 0

if __name__ == '__main__':
    main('PyCharm')