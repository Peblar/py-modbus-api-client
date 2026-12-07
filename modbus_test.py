# Copyright (c) 2025 Prodrive Technologies New Energies B.V.
# This code is licensed under MIT license (see LICENSE for details)

import sys
from peblar_modbusclient.modbus import Modbus
from peblar_modbusclient.registers import ModbusAddresses

def main():
    print("Reading/Writing all modbus registers...")
    modbus = Modbus(sys.argv[1])
    try:
        connectors = modbus.connector_instances()
    except ValueError as exc:
        sys.exit(f"Unable to discover Modbus API or connectors: {exc}")

    for address in ModbusAddresses:
        if address.value.decoder is None or (address == ModbusAddresses.sConnectorCountAddress and not connectors):
            continue
        instances = (0, *connectors) if address.value.per_connector else (0,)
        for connector in instances:
            label = "system" if connector == 0 else f"connector {connector}"
            print(f"Read {address.name} ({label}): ", end="")
            try:
                print(modbus.read(address, connector=connector))
            except ValueError:
                print("Failure")

    for address in ModbusAddresses:
        if address.value.encoder is not None:
            instances = (0, *connectors) if address.value.per_connector else (0,)
            for connector in instances:
                label = "system" if connector == 0 else f"connector {connector}"
                print(f"Write '1' to {address.name} ({label}): ", end="")
                try:
                    modbus.write(address, 1, connector=connector)
                    print("Success")
                except ValueError:
                    print("Failure")


if __name__ == "__main__":
    main()