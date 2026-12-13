from BaseRobot import *
from utils import RescaleBatteryVoltage
from pybricks.tools import StopWatch, wait

import run0
import run1
import run2
import run3
import run4
import run5

br: BaseRobot = BaseRobot()
br.hub.system.set_stop_button({Button.LEFT, Button.RIGHT})

# 4 runs total. runs and runNames must stay the same length and in the same
# order -- runNames[i] is the number shown on the hub for runs[i].
runs = [run0, run1, run2, run3, run4, run5]
runNames = [0, 1, 2, 3, 4, 5]
runNumber = 0

stopwatch = StopWatch()

# Changing runs
def changeRun(buttonPressed = "LEFT"):
    global runNumber
    if buttonPressed == "RIGHT":
        if runNumber == len(runs) - 1:
                runNumber = 0
        else:
                runNumber += 1
    else:
        if runNumber == 0:
                runNumber = len(runs) - 1
        else:
            runNumber -= 1
    wait(300)


br.leftColorSensor.lights.off()
br.rightColorSensor.lights.off()

while True:
    #Always running code (displaying stats)
    br.hub.display.number(runNames[runNumber])
    
    #Changing runs
    if br.hub.buttons.pressed() == {Button.RIGHT}:
        changeRun("RIGHT")
    elif br.hub.buttons.pressed() == {Button.LEFT}:
        changeRun()
    
    #Execute Runs
    if br.hub.buttons.pressed() == {Button.CENTER}:
        print(f"Run #{runNames[runNumber]} attachment change time = {stopwatch.time()/1000}")
        br.driveBase.use_gyro(True)
        br.driveBase.reset()
        stopwatch.reset()
        wait(500)
        runs[runNumber].run(br)
        br.rightAttachmentMotor.stop()
        br.leftAttachmentMotor.stop()
        br.driveBase.stop()
        totalTime = stopwatch.time()/1000
        wait(500)
        print(f"Run {runNames[runNumber]} Time = {totalTime}")
        changeRun("RIGHT")

    # Battery Percentage
    if (RescaleBatteryVoltage(br.hub.battery.voltage()) < 80):
         br.hub.light.on(Color.RED)
    else:
         br.hub.light.on(Color.GREEN)
