import pyvisa

rm = pyvisa.ResourceManager()
psu = rm.open_resource("USB0::0x05E6::0x2230::9211055::INSTR")

# select channel 1
psu.write("INST:NSEL 1")

# set voltage and current limit
psu.write("VOLT 3.3")
psu.write("CURR 0.5")

# enable output
psu.write("OUTP ON")

# read measurements
voltage = psu.query("MEAS:VOLT?")
current = psu.query("MEAS:CURR?")

print("Voltage:", voltage)
print("Current:", current)