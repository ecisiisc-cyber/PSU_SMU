import pyvisa
import numpy as np
import time

rm = pyvisa.ResourceManager()
psu = rm.open_resource("USB0::0x05E6::0x2230::9211055::INSTR")

psu.write("INST:NSEL 1")
psu.write("CURR 1")

for v in np.arange(0,5.1,0.5):

    psu.write(f"VOLT {v}")
    psu.write("OUTP ON")

    time.sleep(2)

    current = psu.query("MEAS:CURR?")
    print(v, current)
psu.write("OUTP OFF")