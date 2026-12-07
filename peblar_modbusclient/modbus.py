# Copyright (c) 2025 Prodrive Technologies New Energies B.V.
# This code is licensed under MIT license (see LICENSE for details)

from __future__ import annotations

from pyModbusTCP.client import ModbusClient
from typing import Any
from .registers import ModbusAddress, ModbusAddresses

READ_COIL_RANGE = (0, 10_000)
DISCRETE_INPUT_RANGE = (10_000, 20_000)
INPUT_REGISTER_RANGE = (30_000, 40_000)
HOLDING_REGISTER_RANGE = (40_000, 50_000)

def in_range(value: int, range: tuple[int, int]):
    start, end = range
    return start <= value < end

class Modbus():
    def __init__(self, host: str, port: int = 502):
        self._c = ModbusClient(host=host, port=port, auto_open=True)

    def connector_instances(self):
        major = self.read(ModbusAddresses.sModbusApiVersionMajor)
        minor = self.read(ModbusAddresses.sModbusApiVersionMinor)
        if major != 1:
            raise ValueError(f"Unsupported Modbus API version {major}.{minor}")
        if minor == 0:
            return range(0)
        count = self.read(ModbusAddresses.sConnectorCountAddress)
        if count not in (1, 2):
            raise ValueError(f"Unsupported connector count: {count}")
        return range(1, count + 1)

    @staticmethod
    def _address(addr: ModbusAddress, connector: int):
        if type(connector) is not int or connector not in (0, 1, 2):
            raise ValueError("Connector must be 0 (system), 1 or 2")
        if connector and not addr.per_connector:
            raise ValueError("This register is only available at system level")
        return addr.address + connector * 1000

    def read(self, addr: ModbusAddress | ModbusAddresses, connector: int = 0):
        if isinstance(addr, ModbusAddresses):
            addr = addr.value

        assert addr.decoder is not None, "No decoder available for this address. Read likely not supported"
        address = self._address(addr, connector)

        if in_range(address, READ_COIL_RANGE):
            func = self._c.read_coils
        elif in_range(address, DISCRETE_INPUT_RANGE):
            raise NotImplementedError("Discrete input not yet implemented")
        elif in_range(address, INPUT_REGISTER_RANGE):
            func = self._c.read_input_registers
        elif in_range(address, HOLDING_REGISTER_RANGE):
            func = self._c.read_holding_registers
        else:
            raise NotImplementedError("Address out of range")

        val = func(address, addr.size)
        if val:
            return addr.decoder(val)
        else:
            raise ValueError

    def write(self, addr: ModbusAddress | ModbusAddresses, data: Any, connector: int = 0):
        if isinstance(addr, ModbusAddresses):
            addr = addr.value

        address = self._address(addr, connector)
        encoded_data = addr.encoder(data)

        if addr.size != 1:  # If only single register is written
            prepended = ([0] * (addr.size - len(encoded_data))) + encoded_data
            resp = self._c.write_multiple_registers(address, prepended)
        else:
            resp = self._c.write_single_register(address, encoded_data)

        if not resp:
            raise ValueError
