# Peblar py-modbus-api-client

## Introduction
This tool serves as a basic example how to consume the Peblar Modbus API with Python.

## Preparation
To run the project, you need the following dependencies:
  * Python3

Set up the virtual env:
  * `python -m venv venv` (see https://docs.python.org/3/tutorial/venv.html)
    * On Windows: `.\venv\Scripts\activate`
    * On Linux: `source venv/bin/activate`

Install the python dependencies with pip:
  * `pip install -r requirements.txt`

## Execute
Run the script:
`python modbus_test.py <hostname/IP>`

The example checks the Modbus API version first. API 1.0 uses only system
registers. With API 1.1 or later (major version 1), it reads `ConnectorCount`
and also accesses each available connector's registers. System registers use
instance 0; connector instances use an offset of 1000 per connector.
System-level session energy, CP state and lock state are deprecated in API 1.1
and mapped to connector 1.

Example output for a single-connector charger with API 1.1 (values and failures
depend on the charger, its configuration and Modbus permissions):

```text
Reading/Writing all modbus registers...
Read sEnergyTotalAddress (system): 0
Read sEnergyTotalAddress (connector 1): 0
Read sSessionEnergyAddress (system): 0
Read sSessionEnergyAddress (connector 1): 0
Read sPowerPhase1Address (system): 0
Read sPowerPhase1Address (connector 1): 0
Read sPowerPhase2Address (system): Failure
Read sPowerPhase2Address (connector 1): Failure
Read sPowerPhase3Address (system): Failure
Read sPowerPhase3Address (connector 1): Failure
Read sPowerTotalAddress (system): 0
Read sPowerTotalAddress (connector 1): 0
Read sVoltagePhase1Address (system): 232
Read sVoltagePhase1Address (connector 1): 232
Read sVoltagePhase2Address (system): Failure
Read sVoltagePhase2Address (connector 1): Failure
Read sVoltagePhase3Address (system): Failure
Read sVoltagePhase3Address (connector 1): Failure
Read sCurrentPhase1Address (system): 0
Read sCurrentPhase1Address (connector 1): 0
Read sCurrentPhase2Address (system): Failure
Read sCurrentPhase2Address (connector 1): Failure
Read sCurrentPhase3Address (system): Failure
Read sCurrentPhase3Address (connector 1): Failure
Read sSerialNumberAddress (system): 25-12-A2V-B3W
Read sProductNumberAddress (system): 6001-2194-0801
Read sFwIdentifierAddress (system): 1.10.0-PT
Read sHwIdentifierAddress (system): 0
Read sPhaseCountAddress (system): 1
Read sIndepRelayAddress (system): 0
Read sConnectorCountAddress (system): 1
Read sCurrentLimitSourceAddress (system): CurrentLimitSource.CHARGING_CABLE
Read sCurrentLimitSourceAddress (connector 1): CurrentLimitSource.CHARGING_CABLE
Read sCurrentLimitActualAddress (system): 0
Read sCurrentLimitActualAddress (connector 1): 0
Read sModbusCurrentLimitAddress (system): 6000
Read sModbusCurrentLimitAddress (connector 1): 6000
Read sForce1PhaseAddress (system): False
Read sForce1PhaseAddress (connector 1): False
Read sWlanSignalStrenthAddress (system): -1000
Read sCellSignalStrenthAddress (system): -1000
Read sUptimeAddress (system): 96489
Read sCpStateAddress (system): A
Read sCpStateAddress (connector 1): A
Read sLockStateAddress (system): False
Read sLockStateAddress (connector 1): False
Read sActiveWarning1Address (system): 0
Read sActiveWarning1Address (connector 1): 0
Read sActiveWarning2Address (system): 0
Read sActiveWarning2Address (connector 1): 0
Read sActiveWarning3Address (system): 0
Read sActiveWarning3Address (connector 1): 0
Read sActiveWarning4Address (system): 0
Read sActiveWarning4Address (connector 1): 0
Read sActiveWarning5Address (system): 0
Read sActiveWarning5Address (connector 1): 0
Read sActiveError1Address (system): 0
Read sActiveError1Address (connector 1): 0
Read sActiveError2Address (system): 0
Read sActiveError2Address (connector 1): 0
Read sActiveError3Address (system): 0
Read sActiveError3Address (connector 1): 0
Read sActiveError4Address (system): 0
Read sActiveError4Address (connector 1): 0
Read sActiveError5Address (system): 0
Read sActiveError5Address (connector 1): 0
Read sModbusApiVersionMajor (system): 1
Read sModbusApiVersionMinor (system): 1
Write '1' to sModbusCurrentLimitAddress (system): Success
Write '1' to sModbusCurrentLimitAddress (connector 1): Success
Write '1' to sForce1PhaseAddress (system): Failure
Write '1' to sForce1PhaseAddress (connector 1): Failure
```

For a dual-connector charger, connector-scoped registers also have a
`connector 2` line. For example (other lines omitted):

```text
Read sEnergyTotalAddress (system): 12000
Read sEnergyTotalAddress (connector 1): 5000
Read sEnergyTotalAddress (connector 2): 7000
...
Read sConnectorCountAddress (system): 2
...
Read sCpStateAddress (system): A
Read sCpStateAddress (connector 1): A
Read sCpStateAddress (connector 2): C
...
Write '1' to sModbusCurrentLimitAddress (system): Success
Write '1' to sModbusCurrentLimitAddress (connector 1): Success
Write '1' to sModbusCurrentLimitAddress (connector 2): Success
Write '1' to sForce1PhaseAddress (system): Success
Write '1' to sForce1PhaseAddress (connector 1): Success
Write '1' to sForce1PhaseAddress (connector 2): Success
```

On API 1.0, output contains only `(system)` lines and no connector count;
the connector-specific addresses are not available in that version.

When using the client directly, call `modbus.connector_instances()` first and
pass an available instance to `modbus.read(address, connector=instance)` or
`modbus.write(address, value, connector=instance)`. Omit `connector` for the
system register.
