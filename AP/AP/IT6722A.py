import time

import pyvisa


def connect_power_supply(address):
    """连接电源并返回电源对象"""
    rm = pyvisa.ResourceManager()
    power_supply = rm.open_resource(address)
    return power_supply

def set_voltage(power_supply, voltage):
    """设置电源电压"""
    power_supply.write(f'VOLT {voltage}')

def set_current(power_supply, current):
    """设置电源电流"""
    power_supply.write(f'CURR {current}')

def power_on(power_supply):
    """打开电源输出"""
    power_supply.write('OUTPUT ON')

def power_off_output(power_supply):
    """关闭电源输出"""
    power_supply.write('OUTPUT OFF')

def get_voltage(power_supply):
    """获取电源电压"""
    return power_supply.query('MEAS:VOLT?')

def get_current(power_supply):
    """获取电源电流"""
    return power_supply.query('MEAS:CURR?')

def main():
    # 电源地址，请根据实际情况修改
    power_supply_address = 'USB0::0x2EC7::0x6700::802259073787270118::INSTR'
    ps = connect_power_supply(power_supply_address)

    # 设置电压为 5V，电流为 1A
    set_voltage(ps, 12.0)
    set_current(ps, 20.0)
    power_on(ps)

    # 每隔 1 秒读取并打印一次电压和电流，持续 10 秒
    for _ in range(10):
        voltage = get_voltage(ps)
        current = get_current(ps)
        print(f'当前电压：{voltage}V，当前电流：{current}A')
        time.sleep(1)

    # 关闭电源连接
    ps.close()

if __name__ == '__main__':
    main()