"""Constants for the Kostal Modbus Control integration."""

DOMAIN = "kostal_modbus_control"
CONF_PORT = "port"
CONF_UNIT_ID = "unit_id"
CONF_MODBUS_TIMEOUT = "modbus_timeout"  # The configured timeout on the inverter
CONF_INVERTER_TYPE = "inverter_type"
INVERTER_TYPE_HYBRID = "hybrid"
INVERTER_TYPE_BI = "bi"

DEFAULT_PORT = 1502
DEFAULT_UNIT_ID = 71
DEFAULT_MODBUS_TIMEOUT = 30  # Default inverter timeout setting

# Modbus Registers (Holding Registers)
REG_MODBUS_BYTE_ORDER = 5        # Modbus byte order - U16 (0x05) 0=little-endian CDAB, 1=big-endian ABCD
REG_MANUFACTURER = 535        # Inverter Manufacturer (String 16)
REG_MODEL = 768               # Productname (String 32)
REG_POWER_CLASS = 800         # Power class e.g. "10" (String 32). "7.0" on a G1, "L G3" on a G3
REG_INVERTER_MAX_POWER = 531  # Inverter max power (W) - U16 (0x213). 6999 on a G1 7.0, 15000 on a G3 L 15 kW
REG_SERIAL = 559              # Inverter Serial Number (String 16)
REG_SOFTWARE_VERSION = 58     # Overall software version (UI / SW) - String 13 (0x3A)
SOFTWARE_VERSION_LENGTH = 13  # Registers, per the Kostal register table
# Fallback for inverters without register 58 (PLENTICORE plus G1): the web
# API reports the same UI version without logging in. On a G3 both sources
# return 3.07.00.25886; a G1 answers 01.30.12092 here and nothing over Modbus.
REST_VERSION_PATH = "/api/v1/info/version"
REST_VERSION_TIMEOUT_SECONDS = 10
REST_VERSION_RETRY_SECONDS = 600  # After a failed fetch, e.g. web server still starting
REG_INVERTER_STATE = 56       # Inverter state - U32 (0x38)
# External battery management (Kostal Modbus doc section 3.4). Setpoints are
# signed: negative = charge, positive = discharge. The integration controls the
# battery with the absolute setpoints in Watts; the inverter holds a setpoint
# for about 30 s after the last write, then falls back to its own control.
REG_BATTERY_AC_POWER_SETPOINT_W = 1026      # Battery charge power (AC) setpoint, absolute (W) - Float (0x402) RW. PLENTICORE BI and (MP) G3 only; used for BI
REG_BATTERY_DC_POWER_SETPOINT_W = 1034      # Battery charge power (DC) setpoint, absolute (W) - Float (0x40A) RW. Used for hybrid inverters
REG_BATTERY_MAX_CHARGE_POWER_W = 1038       # Battery max. charge power limit, absolute (W) - Float (0x40E) RW. Written 0 to block charging
REG_BATTERY_MAX_DISCHARGE_POWER_W = 1040    # Battery max. discharge power limit, absolute (W) - Float (0x410) RW. Written 0 by discharge holds when the 1040 option is on; otherwise they use the min SOC (1042)
REG_BATTERY_MIN_SOC = 1042        # Minimum SOC % - Float (0x412) RW
REG_BATTERY_MAX_SOC = 1044        # Maximum SOC % - Float (0x414) RW

# Maximum battery control power. Hybrid inverters: the documented nominal
# battery current (Inom) of the inverter generation — the first number of the
# software version: 01.30.12092 = G1, 02.15.xxxxx = G2, 3.07.00.xxxxx = G3 (and
# MP G3) — times the battery's maximum voltage. The current is not read from
# the inverter, as the reported values fall with what the battery allows: 1076
# is not based on Inom with every battery (with a Dyness Tower on a G1 it is the
# battery's own charge limit at the actual voltage). The maximum voltage is read
# from SunSpec model 802 (VMax) when the inverter reports it. Otherwise it is
# learned as the highest battery voltage seen at a state of charge of at least
# BATTERY_FULL_SOC, and kept across restarts.
# Until then the inverter max power (register 531) is used — the power class
# is not a number on a G3. A limit that is too high is harmless, as the
# inverter clamps a setpoint above its limit itself, while one that is too low
# locks the user out.
BATTERY_FULL_SOC = 99.0
# SunSpec models follow each other from the base address. Where a model starts
# differs between inverters (a G1 has no model 203), so the list is walked.
SUNSPEC_BASE_ADDRESS = 40000
SUNSPEC_MARKER = 0x53756E53  # "SunS", readable only as both registers together
SUNSPEC_END_MODEL_ID = 0xFFFF
SUNSPEC_MAX_MODELS = 32
SUNSPEC_BATTERY_MODEL_ID = 802
# Offsets within model 802, counted from its first point after the ID and length
SUNSPEC_BATTERY_VMAX_OFFSET = 33
SUNSPEC_BATTERY_V_SF_OFFSET = 57
# A value outside this range is not a usable maximum voltage: 0 without a
# battery, 0xFFFF when not implemented
BATTERY_MAX_VOLTAGE_RANGE = (100.0, 1000.0)
KEY_BATTERY_MAX_VOLTAGE_SUNSPEC = "battery_max_voltage_sunspec"
# What the maximum battery control power is based on, shown by the
# Battery Max Control Power Source sensor
MAX_POWER_SOURCE_SUNSPEC = "Reported by the inverter (SunSpec)"
MAX_POWER_SOURCE_LEARNED = "Learned after full charge"
MAX_POWER_SOURCE_INVERTER_MAX_POWER = "Inverter max power (waiting for full charge)"
MAX_POWER_SOURCE_BATTERY_VOLTAGE = "Battery voltage (waiting for full charge)"
MAX_POWER_SOURCE_BI_POWER_CLASS = "Power class"
MAX_POWER_SOURCE_BI_DISCHARGE_LIMIT = "Battery discharge limit 1078"
BATTERY_NOMINAL_CURRENT_BY_GENERATION = {
    1: 13.0,  # PLENTICORE plus G1
    2: 13.0,  # PLENTICORE plus G2
    3: 30.0,  # PLENTICORE G3 / MP G3
}
# PLENTICORE BI: the AC setpoint is limited by the nominal AC power, i.e. the
# power class (register 800) of the BI 5.5/26 or BI 10/26 — the 26 A battery
# current is not reachable within it.
BI_NOMINAL_POWER_BY_POWER_CLASS = {
    5.5: 5500.0,    # PLENTICORE BI 5.5/26
    10.0: 10000.0,  # PLENTICORE BI 10/26
}

# I/O Board Output Registers
REG_IO_OUTPUT_1 = 608             # I/O-Board Switched Output 1 - U16 (0x260) RW
REG_IO_OUTPUT_2 = 609             # I/O-Board Switched Output 2 - U16 (0x261) RW
REG_IO_OUTPUT_3 = 610             # I/O-Board Switched Output 3 - U16 (0x262) RW
REG_IO_OUTPUT_4 = 611             # I/O-Board Switched Output 4 - U16 (0x263) RW

# Read-Only Registers (Battery Data)
REG_BATTERY_SOC = 210             # Act. state of charge (%) - Float (0xD2)
# Home consumption and PV, used by Predbat. Floats, like the registers above.
REG_HOME_FROM_BATTERY_W = 106     # Home own consumption from battery (W)
REG_HOME_FROM_GRID_W = 108        # Home own consumption from grid (W)
REG_HOME_FROM_PV_W = 116          # Home own consumption from PV (W)
REG_HOME_CONSUMPTION_TOTAL_WH = 118  # Total home consumption (Wh)
REG_PV_ENERGY_TOTAL_WH = 1056     # Total DC PV energy, sum of all PV inputs (Wh)
REG_PV_POWER_W = 1066             # Total DC power, sum of all PV inputs (W)
# Total yield (320) and daily yield (322) are the inverter's AC output, battery
# discharge included, so PV energy comes from 1056 instead.
# Grid energy from the inverter's meter model (SunSpec 203), U32 big-endian.
# G2 from SW 02.12, G3 from 3.04.01; a G1 does not have it.
REG_GRID_ENERGY_EXPORTED_WH = 40346
REG_GRID_ENERGY_IMPORTED_WH = 40354
REG_BATTERY_TEMP = 214            # Battery Temperature (°C) - Float (0xD6)
REG_BATTERY_VOLTAGE = 216         # Battery Voltage (V) - Float (0xD8)
REG_BATTERY_CURRENT = 200         # Actual battery charge (-) / discharge (+) current (A) - Float (0xC8)
REG_BATTERY_CYCLES = 194          # Number of battery cycles - Float (0xC2)
REG_BATTERY_GROSS_CAPACITY = 512  # Battery gross capacity (Ah) - U32 (0x200)
# Coordinator data key for the value above. Register 512 is also the KSEM's
# imported-energy register, and both devices are read into the same dict, so
# the KSEM value would otherwise overwrite the gross capacity.
KEY_BATTERY_GROSS_CAPACITY = "battery_gross_capacity_value"
REG_BATTERY_MODEL_ID = 525        # Battery Model ID - U32 (0x20D)
REG_BATTERY_BMS_SERIAL = 527      # Battery serial number - U32 (0x20F)
REG_BATTERY_POWER = 582           # Actual battery charge/discharge power (W) - S16, negative=charge
REG_BATTERY_FIRMWARE = 586        # Battery Firmware - U32 (0x24A)
REG_BATTERY_TYPE = 588            # Battery type - U16 (0x24C)

# Read-Only Registers (Grid/Powermeter)
REG_TOTAL_ACTIVE_POWER = 252      # Grid power (powermeter) (W) - Float (0xFC)
REG_VOLTAGE_PHASE1 = 230          # Voltage phase 1 powermeter (V) - Float (0xE6)
REG_VOLTAGE_PHASE2 = 240          # Voltage phase 2 powermeter (V) - Float (0xF0)
REG_VOLTAGE_PHASE3 = 250          # Voltage phase 3 powermeter (V) - Float (0xFA)
REG_CURRENT_PHASE1 = 222          # Current phase 1 powermeter (A) - Float (0xDE)
REG_CURRENT_PHASE2 = 232          # Current phase 2 powermeter (A) - Float (0xE8)
REG_CURRENT_PHASE3 = 242          # Current phase 3 powermeter (A) - Float (0xF2)
# The phase currents are unsigned; the active power per phase gives the
# direction (positive = import from the grid, negative = export)
REG_ACTIVE_POWER_PHASE1 = 224     # Active power phase 1 powermeter (W) - Float (0xE0)
REG_ACTIVE_POWER_PHASE2 = 234     # Active power phase 2 powermeter (W) - Float (0xEA)
REG_ACTIVE_POWER_PHASE3 = 244     # Active power phase 3 powermeter (W) - Float (0xF4)
REG_SENSOR_TYPE = 1082            # Installed sensor type - U8 (0x43A)

SENSOR_TYPE_MAP = {
    0x00: "SDM 630 (B+G E-Tech GmbH)",
    0x01: "B-Control EM-300 LR (TQ Systems)",
    0x02: "Reserved",
    0x03: "KOSTAL Smart Energy Meter (KOSTAL)",
    0xFF: "No sensor",
}
SENSOR_TYPE_KSEM = 0x03
SENSOR_TYPE_NONE = 0xFF

INVERTER_STATE_MAP = {
    0: "Off",
    1: "Init",
    2: "IsoMeas",
    3: "GridCheck",
    4: "StartUp",
    5: "-",
    6: "FeedIn",
    7: "Throttled",
    8: "ExtSwitchOff",
    9: "Update",
    10: "Standby",
    11: "GridSync",
    12: "GridPreCheck",
    13: "GridSwitchOff",
    14: "Overheating",
    15: "Shutdown",
    16: "ImproperDcVoltage",
    17: "ESB",
    18: "Unknown",
}

REG_BATTERY_MAX_CHARGE_LIMIT = 1076    # Maximum charge power limit, read-out from battery (W) - Float
REG_BATTERY_MAX_DISCHARGE_LIMIT = 1078 # Maximum discharge power limit, read-out from battery (W) - Float
REG_BATTERY_WORK_CAPACITY = 1068       # Battery work capacity (Wh) - Float
REG_BATTERY_MGMT_MODE = 1080          # Battery management mode - U8

# Battery management modes reported by register 1080. Only MODBUS accepts the
# external charge/discharge commands this integration sends — in the other two
# modes the inverter silently ignores every write.
BATTERY_MGMT_MODE_NONE = 0x00
BATTERY_MGMT_MODE_DIGITAL_IO = 0x01
BATTERY_MGMT_MODE_MODBUS = 0x02
BATTERY_MGMT_MODE_MAP = {
    BATTERY_MGMT_MODE_NONE: "No external battery management",
    BATTERY_MGMT_MODE_DIGITAL_IO: "External battery management via digital I/O",
    BATTERY_MGMT_MODE_MODBUS: "External battery management via Modbus protocol",
}

BATTERY_TYPE_MAP = {
    0x0000: "No battery (PV only)",
    0x0002: "PIKO Battery Li",
    0x0004: "BYD",
    0x0008: "BMZ",
    0x0010: "AXIstorage Li SH",
    0x0040: "LG",
    0x0200: "Pyontech Force H",
    0x0400: "AXIstorage Li SV",
    0x1000: "Dyness Tower / TowerPro",
    0x2000: "VARTA.wall",
    0x4000: "ZYC",
}

BATTERY_TYPE_BYD = 0x0004

# Battery Model ID (register 525) decoded for BYD packs
BYD_MODEL_MAP = {
    1: "HVS 5.1",
    2: "HVS 7.7",
    3: "HVS 10.2",
    4: "HVS 12.8",
    5: "HVM 8.3",
    6: "HVM 11.0",
    7: "HVM 13.8",
    8: "HVM 16.6",
    9: "HVM 19.3",
    10: "HVM 22.1",
}

# Entity descriptions (Sensors)
SENSOR_BATTERY_SOC = "battery_soc"
SENSOR_BATTERY_POWER = "battery_power"
SENSOR_BATTERY_VOLTAGE = "battery_voltage"
SENSOR_BATTERY_TEMP = "battery_temp"
SENSOR_BATTERY_MAX_CHARGE_LIMIT = "battery_max_charge_limit"
SENSOR_BATTERY_MAX_DISCHARGE_LIMIT = "battery_max_discharge_limit"
SENSOR_TOTAL_ACTIVE_POWER = "total_active_power"
SENSOR_VOLTAGE_PHASE1 = "voltage_phase1"
SENSOR_VOLTAGE_PHASE2 = "voltage_phase2"
SENSOR_VOLTAGE_PHASE3 = "voltage_phase3"
SENSOR_CURRENT_PHASE1 = "current_phase1"
SENSOR_CURRENT_PHASE2 = "current_phase2"
SENSOR_CURRENT_PHASE3 = "current_phase3"
SENSOR_SENSOR_TYPE = "sensor_type"
SENSOR_EMS_STATUS = "ems_status"
SENSOR_EMS_CHARGE_LIMIT_POWER = "ems_charge_limit_power"
SENSOR_PREDBAT_STATUS = "predbat_status"
SENSOR_PREDBAT_MODE = "predbat_mode"
SENSOR_PREDBAT_BEST_SOC_MAX = "predbat_best_soc_max"
SENSOR_PV_POWER = "pv_power"
SENSOR_BATTERY_LOSS = "battery_loss"
SENSOR_BATTERY_LOSS_DISCHARGE = "battery_loss_discharge"
SENSOR_INVERTER_LOSS = "inverter_loss"
SENSOR_HOME_POWER = "home_power"
SENSOR_HOME_CONSUMPTION_TOTAL = "home_consumption_total"
SENSOR_PV_ENERGY_TOTAL = "pv_energy_total"
SENSOR_GRID_ENERGY_IMPORTED_TOTAL = "grid_energy_imported_total"
SENSOR_GRID_ENERGY_EXPORTED_TOTAL = "grid_energy_exported_total"
SENSOR_BATTERY_DC_POWER_SETPOINT = "battery_dc_power_setpoint"
SENSOR_BATTERY_AC_POWER_SETPOINT = "battery_ac_power_setpoint"
SENSOR_BATTERY_MAX_CONTROL_POWER = "battery_max_control_power"
SENSOR_BATTERY_MAX_CONTROL_POWER_SOURCE = "battery_max_control_power_source"
SENSOR_BATTERY_MAX_VOLTAGE = "battery_max_voltage"
SENSOR_INVERTER_MAX_POWER = "inverter_max_power"
SENSOR_BATTERY_MAX_CHARGE_POWER_LIMIT = "battery_max_charge_power_limit"
SENSOR_BATTERY_MAX_DISCHARGE_POWER_LIMIT = "battery_max_discharge_power_limit"
SENSOR_BATTERY_WORK_CAPACITY = "battery_work_capacity"
SENSOR_BATTERY_MGMT_MODE = "battery_mgmt_mode"
SENSOR_BATTERY_TYPE = "battery_type"
SENSOR_BATTERY_FIRMWARE = "battery_firmware"
SENSOR_BATTERY_BMS_SERIAL = "battery_bms_serial"
SENSOR_SOFTWARE_VERSION = "software_version"
SENSOR_BATTERY_MODEL_ID = "battery_model_id"
SENSOR_BATTERY_MODEL_ID_TEXT = "battery_model_id_text"
SENSOR_BATTERY_GROSS_CAPACITY = "battery_gross_capacity"
SENSOR_BATTERY_CYCLES = "battery_cycles"
SENSOR_BATTERY_CURRENT = "battery_current"
SENSOR_BATTERY_MIN_SOC = "battery_min_soc"
SENSOR_BATTERY_MAX_SOC = "battery_max_soc"
SENSOR_INVERTER_STATE = "inverter_state"
SENSOR_INVERTER_STATE_TEXT = "inverter_state_text"
SENSOR_INVERTER_CONTROL_STATUS = "inverter_control_status"
SENSOR_INVERTER_CONTROL_TARGET_POWER = "inverter_control_target_power"
SENSOR_INVERTER_CONTROL_HOUSE_LOAD = "inverter_control_house_load"

# KSEM (KOSTAL Smart Energy Meter) Modbus configuration
CONF_KSEM_HOST = "ksem_host"
CONF_KSEM_PORT = "ksem_port"
DEFAULT_KSEM_PORT = 502
KSEM_SLAVE_ID = 1
KSEM_SCALE = 0.0001                   # int64 raw → kWh
REG_KSEM_ENERGY_IMPORTED = 512        # Consumption from grid (int64)
REG_KSEM_ENERGY_EXPORTED = 516        # Feed-in to grid (int64)
REG_KSEM_GRID_POWER_TOTAL = 40972     # Grid power Total (int32)
REG_KSEM_SUM_OUTPUT_INVERTER_AC = 40974  # Sum output inverter AC (int32)
REG_KSEM_SUM_PV_POWER_INVERTER_DC = 40976  # Sum pv power inverter DC (int32)
REG_KSEM_HOME_CONSUMPTION = 40982     # Home consumption (int32)
REG_KSEM_BATTERY_CHARGE_DISCHARGE_DC = 40984  # Sum battery charge / discharge DC (int32)
REG_KSEM_SYSTEM_SOC = 40986           # System state of charge (uint16)
REG_KSEM_HOME_CONSUMPTION_FROM_PV = 40988  # Home consumption from PV (uint32)
REG_KSEM_HOME_CONSUMPTION_FROM_BATTERY = 40990  # Home consumption from battery (uint32)
REG_KSEM_HOME_CONSUMPTION_FROM_GRID = 40992  # Home consumption from grid (uint32)
SENSOR_KSEM_ENERGY_IMPORTED = "ksem_energy_imported"
SENSOR_KSEM_ENERGY_EXPORTED = "ksem_energy_exported"
SENSOR_KSEM_GRID_POWER_TOTAL = "ksem_grid_power_total"
SENSOR_KSEM_SUM_OUTPUT_INVERTER_AC = "ksem_sum_output_inverter_ac"
SENSOR_KSEM_SUM_PV_POWER_INVERTER_DC = "ksem_sum_pv_power_inverter_dc"
SENSOR_KSEM_HOME_CONSUMPTION = "ksem_home_consumption"
SENSOR_KSEM_BATTERY_CHARGE_DISCHARGE_DC = "ksem_battery_charge_discharge_dc"
SENSOR_KSEM_SYSTEM_SOC = "ksem_system_soc"
SENSOR_KSEM_HOME_CONSUMPTION_FROM_PV = "ksem_home_consumption_from_pv"
SENSOR_KSEM_HOME_CONSUMPTION_FROM_BATTERY = "ksem_home_consumption_from_battery"
SENSOR_KSEM_HOME_CONSUMPTION_FROM_GRID = "ksem_home_consumption_from_grid"

# Dispatcher signal for EMS status updates (append _{entry_id} when used)
SIGNAL_EMS_STATUS_UPDATED = "kostal_modbus_ems_status"
SIGNAL_PREDBAT_STATUS_UPDATED = "kostal_modbus_predbat_status"
SIGNAL_INVERTER_CONTROL_UPDATED = "kostal_modbus_inverter_control"

# Default loop interval in seconds (from automation: usually 15s)
LOOP_INTERVAL = 15

# Grid control from an external Home Assistant grid-power entity, for
# inverters without a smart meter. Configured in the options flow; the
# Inverter Control switch only exists while a grid entity is selected.
CONF_SOURCE_GRID_POWER_ENTITY = "source_grid_power_entity"
CONF_GRID_TARGET_W = "grid_target_w"
CONF_GRID_DEADBAND_W = "grid_deadband_w"
CONF_EXTERNAL_CONTROL_MAX_DISCHARGE_W = "external_control_max_discharge_w"
CONF_EXTERNAL_CONTROL_MAX_CHARGE_W = "external_control_max_charge_w"
CONF_EXTERNAL_CONTROL_HYSTERESIS_W = "external_control_hysteresis_w"
CONF_EXTERNAL_CONTROL_EMA_ALPHA = "external_control_ema_alpha"
DEFAULT_GRID_TARGET_W = 0.0
# Alpha applies once per grid reading. Default 0.8 is tuned on a PLENTICORE G3
# with a grid entity updating every 8-10 s (Kostal Plenticore integration): a
# 2-2.5 kW load step settled within ±50 W in about 25-30 s without overshoot,
# where 0.3 took about 90 s. For a grid entity updating every second, a
# closed-loop simulation found 0.3 better: with 50/50/0.3, 50 W measurement
# noise, a 3 s inverter response and 2 s entity lag the grid held within
# ~70 W, while 0.5 started to hunt (±400 W).
DEFAULT_GRID_DEADBAND_W = 50.0
# Max charge/discharge power have no default: without a stored value they
# follow the maximum battery control power, like the charge/discharge rates.
DEFAULT_EXTERNAL_CONTROL_HYSTERESIS_W = 50.0
DEFAULT_EXTERNAL_CONTROL_EMA_ALPHA = 0.8
MIN_EXTERNAL_CONTROL_EMA_ALPHA = 0.05
# Grid control recalculates whenever the grid entity reports a new value, but
# at most once per GRID_CONTROL_MIN_UPDATE_SECONDS. The loop interval is the
# fallback for an entity that stops updating, and keeps the inverter's Modbus
# timeout from expiring.
GRID_CONTROL_MIN_UPDATE_SECONDS = 1.0
GRID_CONTROL_LOOP_INTERVAL = 5

# Predbat auto-detect
PREDBAT_MODE_ENTITY = "select.predbat_mode"
PREDBAT_ACTIVE_MODES = frozenset({
    "Control SOC only",
    "Control charge",
    "Control charge & discharge",
})
# Predbat charge hysteresis in percent points relative to
# predbat.best_charge_limit: charging starts at or below limit - start delta and
# stops at limit + hold delta. The min SOC hold itself is at the limit.
PREDBAT_CHARGE_START_DELTA = 1.0
PREDBAT_HOLD_DELTA = 1.0
# Margin on top of the inverter timeout before anything is written after a
# charge or discharge stop. Every write to the battery management registers
# restarts the inverter's external control timeout — a min SOC keep-alive on
# 1042 kept a stopped 1034 charge running on a G3 — so the inverter only gets
# back to internal control when nothing is written for the whole timeout.
CONTROL_SETTLE_MARGIN_SECONDS = 15.0
# Predbat holds the battery on its reserve while Charge Start is off. Above the
# reserve's resting value Predbat is asking for a hold at that SOC.
PREDBAT_RESERVE_ENTITY = "input_number.predbat_reserve"
PREDBAT_RESERVE_INACTIVE_PERCENT = 5.0
# Battery size Predbat calculates from what it measures going into the battery.
# input_number.predbat_best_soc_max is in kWh on Predbat's own scale, so the
# Battery Maximum SOC Limit is converted with this size, and is unknown without
# it: the capacity the inverter reports can be the gross size.
PREDBAT_CAPACITY_ENTITY = "sensor.predbat_soc_max_calculated"
# Predbat only raises the reserve with Set Reserve on, so it is turned on while
# Predbat is in an active control mode.
PREDBAT_SET_RESERVE_ENTITY = "switch.predbat_set_reserve_enable"

# Grid connection point export threshold (Watts) that must be sustained for
# PREDBAT_LOW_POWER_SUSPEND_DELAY_SECONDS before the low-power charge loop
# stops writing the charge setpoint, letting the inverter's own timeout on
# the power setpoint expire and fall back to internal 0-export self-consumption
# control (which reacts faster than this integration's own loop).
PREDBAT_LOW_POWER_EXPORT_THRESHOLD_WATTS = 100.0
PREDBAT_LOW_POWER_SUSPEND_DELAY_SECONDS = 30.0

# Tolerance fraction subtracted from the low-power setpoint before comparing
# against measured battery charging power (register 582, DC) to decide whether
# to resume writes. The comparison is relative to the setpoint size, not a
# fixed Watt margin, or it would look "below target" and resume immediately
# after every suspend. On a hybrid inverter the DC setpoint 1034 is met within
# a few Watts; the BI's AC setpoint 1026 includes conversion loss, so it needs
# a wider margin.
PREDBAT_LOW_POWER_RESUME_TOLERANCE_FRACTION = 0.05
PREDBAT_LOW_POWER_RESUME_TOLERANCE_FRACTION_BI = 0.15

# Entity descriptions (Switches)
BUTTON_PREDBAT_CONFIG = "predbat_config"
SWITCH_CHARGE_START = "charge_start"
SWITCH_DISCHARGE_START = "discharge_start"
SWITCH_BLOCK_CHARGE = "block_charge"
SWITCH_BLOCK_DISCHARGE = "block_discharge"
SWITCH_EMS = "ems_grid_protection"
SWITCH_AUTO_RESUME_ON_RECOVERY = "auto_resume_on_recovery"
SWITCH_INVERTER_CONTROL = "inverter_control"
SWITCH_IO_OUTPUT_1 = "io_output_1"
SWITCH_IO_OUTPUT_2 = "io_output_2"
SWITCH_IO_OUTPUT_3 = "io_output_3"
SWITCH_IO_OUTPUT_4 = "io_output_4"

# Entity descriptions (Numbers/Input Numbers)
NUMBER_CHARGE_RATE = "charge_rate"
NUMBER_DISCHARGE_RATE = "discharge_rate"
NUMBER_FUSE_SIZE = "fuse_size"
NUMBER_MIN_SOC_LIMIT = "min_soc_limit"
NUMBER_MAX_SOC_LIMIT = "max_soc_limit"
CONF_HOLD_SOC_OFFSET = "hold_soc_offset"
CONF_HOLD_USE_DISCHARGE_LIMIT = "hold_use_discharge_limit"

# Defaults
# Charge/discharge rates in Watts. A rate follows the maximum battery control
# power until the user sets a lower value. The fallback is only used while the
# maximum is still unknown (e.g. before the first poll); the inverter clamps an
# out-of-range setpoint itself.
POWER_RATE_STEP_W = 100.0
POWER_RATE_FALLBACK_MAX_W = 20000.0

# Learned battery maximum voltage, kept per config entry
STORAGE_VERSION = 1
STORAGE_SAVE_DELAY_SECONDS = 30
DEFAULT_FUSE_SIZE = 25.0  # Amps — old Kostal default; user should set to actual value

# SOC limits. The bottom of the min range and the top of the max range are the
# inverter's own built-in limits, so those values mean "not in use": the value
# is written to register 1042/1044 once, so the release takes effect straight
# away, and nothing is sent afterwards. Any other value is written continuously
# for as long as it is set — see KostalSocLimitNumber in number.py.
MIN_SOC_LIMIT_RANGE = (5.0, 100.0)
MAX_SOC_LIMIT_RANGE = (5.0, 100.0)
DEFAULT_MIN_SOC_LIMIT = MIN_SOC_LIMIT_RANGE[0]
DEFAULT_MAX_SOC_LIMIT = MAX_SOC_LIMIT_RANGE[1]

# Points added on top of a discharge hold's SOC (Predbat's reserve, the Predbat
# target, or the SoC for Block Discharge and Hold for car). With the min SOC
# exactly at the SoC, the SoC the BMS reports can rebound one point once the
# battery stops, so the inverter starts discharging again for a moment.
# 0 keeps the holds as they are.
HOLD_SOC_OFFSET_RANGE = (0.0, 10.0)
DEFAULT_HOLD_SOC_OFFSET = 0.0
# Discharge holds block the discharge limit (1040 = 0) by default, which keeps the
# inverter running. Since the firmware of October 2026 its own standby draw can
# still come from the battery that way. The alternative is the min SOC (1042),
# which stops discharge at 0 A, but a min SOC above the SoC can make the inverter
# drop out of FeedIn.
DEFAULT_HOLD_USE_DISCHARGE_LIMIT = True
# A hold on 1040 also writes the SoC to 1042 when the battery keeps delivering more
# than this for this long. The time also lets a reading from before the block pass.
DISCHARGE_LIMIT_GUARD_POWER_W = 50.0
DISCHARGE_LIMIT_GUARD_SECONDS = 30.0

# EMS settings
EMS_SAFETY_MARGIN = 0.90   # Trigger at 90% of fuse size
EMS_PHASE_VOLTAGE = 230.0  # Fallback phase voltage (V) when the smart meter reports none
