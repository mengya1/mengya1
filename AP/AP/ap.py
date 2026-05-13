import enum
import os
import sys
import time
import unittest
from datetime import datetime
import re
import yaml
import subprocess
import threading
import winsound


class ADBPhoneController:
    """手机ADB控制器，用于控制手机蓝牙和音频播放"""
    
    def __init__(self):
        self.check_adb_connection()
    
    def run_adb(self, cmd):
        """执行ADB命令的通用方法"""
        full_cmd = f"adb {cmd}"
        try:
            result = subprocess.run(
                full_cmd,
                shell=True,
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='ignore',  # 忽略编码错误
                timeout=10
            )
            return result.stdout.strip(), result.stderr.strip()
        except Exception as e:
            return "", str(e)
    
    def check_adb_connection(self):
        """检查ADB设备连接"""
        out, err = self.run_adb("devices")
        if "device" in out and len(out.splitlines()) > 1:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ✅ ADB 设备已连接")
        else:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ❌ 未检测到ADB设备，请检查USB调试")
            raise Exception("ADB设备未连接")
    
    def get_bluetooth_status(self):
        """获取蓝牙当前状态"""
        out, _ = self.run_adb("shell settings get global bluetooth_on")
        return "开启" if out == "1" else "关闭"
    
    def open_bluetooth(self):
        """开启蓝牙"""
        self.run_adb("shell settings put global bluetooth_on 1")
        time.sleep(1.5)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 🔵 蓝牙已：{self.get_bluetooth_status()}")
    
    def close_bluetooth(self):
        """关闭蓝牙"""
        self.run_adb("shell settings put global bluetooth_on 0")
        time.sleep(1.5)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 🔵 蓝牙已：{self.get_bluetooth_status()}")
    
    def check_bluetooth_device_connected(self):
        """检查蓝牙是否连接到设备"""
        # 尝试多种方法检查蓝牙连接状态
        connection_checks = [
            "shell dumpsys bluetooth_manager | grep 'mConnectionState'",
            "shell dumpsys bluetooth | grep 'Connected'",
            "shell hciconfig | grep 'UP RUNNING'"
        ]
        
        for check_cmd in connection_checks:
            try:
                out, _ = self.run_adb(check_cmd)
                if "CONNECTED" in out or "Connected" in out or "UP RUNNING" in out:
                    return True
            except Exception as e:
                pass
        
        return False
    
    def play_audio(self, phone_audio_path):
        """播放手机本地音频"""
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ▶️ 播放音频: {phone_audio_path}")
        
        cmd = f'shell am start -a android.intent.action.VIEW -d "file://{phone_audio_path}" -t audio/wav'
        result = self.run_adb(cmd)
        
        if "Starting" in result[0]:
            time.sleep(2)
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ✅ 播放成功")
            return True
        
        time.sleep(2)
        return True
    
    def stop_audio(self):
        """停止音乐播放"""
        self.run_adb("shell am force-stop com.android.music")
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ⏹️ 已停止音频播放")

# 使用pythonnet 3.x版本的正确方式
import pythonnet
# 对于pythonnet 3.0.5版本，需要显式调用load()方法
from pythonnet import load
load()
# 现在导入clr模块
import clr

# 使用正确的方式引用.NET程序集
clr.AddReference("System.Drawing")
clr.AddReference("System.Windows.Forms")
from System.Drawing import Point
from System.Windows.Forms import Application, Button, Form, Label
from System.IO import Directory, Path
def get_dll_path():
    # 获取当前脚本或可执行文件所在的目录
    if getattr(sys, 'frozen', False):
        # 如果是打包后的可执行文件
        base_path = os.path.dirname(sys.executable)
    else:
        # 如果是普通的 Python 脚本
        base_path = os.path.dirname(os.path.abspath(__file__))
    return base_path


AP_API = os.path.join(get_dll_path(), 'AudioPrecision.API.dll')
AP_API2 = os.path.join(get_dll_path(),  'AudioPrecision.API2.dll')
clr.AddReference(AP_API)
clr.AddReference(AP_API2)
from AudioPrecision.API import *

def extract_number(channel_string):
    # 使用正则表达式提取数字部分
    match = re.search(r'\d+', channel_string)
    if match:
        return int(match.group())  # 将匹配到的数字字符串转换为整数
    return None  # 如果没有匹配到数字，返回None或者其他适当的值

class OutputConnector(enum.Enum):
    AnalogUnbalanced = 1
    AnalogBalanced = 2
    DigitalUnbalanced = 3
    DigitalBalanced = 4
    DigitalOptical = 5


def APxLoad(self, sender, args):  # Initialize the software and set it to Visible
    APx = APx500()
    APx.Visible = True

def APxProject(self, sender, args): # Load the example project file
    # filename = "SampleProject.approjx"
    # directory = Directory.GetCurrentDirectory()
    # fullpath = Path.Combine(directory, filename)
    APx = APx500()
    APx.Visible = True
    APx.OpenProject("D:\pjs\project\pythonProject\AP\SampleProject.approjx")


def APxSignalPath_RMS(OutputConnectorTypeIndex, InputConnectorIndex, MeasurandTypeIndex, ChannelCount,Frequency,GeneratorIndex,AnalogInput_Watters,AnalogOutput_Watters):  # Run the sequence, which will run the Frequency Response measurement
    APx = APx500()
    APx.ShowMeasurement("Signal Path1", "Signal Path Setup")
    # print(OutputConnectorTypeIndex)
    APx.SignalPathSetup.OutputConnector.Type = OutputConnectorType(OutputConnectorTypeIndex)
    APx.SignalPathSetup.InputConnector.Type = InputConnectorType(InputConnectorIndex)
    APx.SignalPathSetup.Measure = MeasurandType(MeasurandTypeIndex)
    APx.SignalPathSetup.AnalogInput.ChannelCount = ChannelCount
    # APx.SignalPathSetup.Channels.Count = 16
    # APx.SignalPathSetup.DigitalOutput.SampleRate.Unit = "dBrA"

    APx.SignalPathSetup.Generator.Frequency.Value = float(Frequency)#单位是hz

    if GeneratorIndex == 0:
        APx.SignalPathSetup.Generator.On = True
        # print("1111111")
    else:
        APx.SignalPathSetup.Generator.On = False
    APx.SignalPathSetup.LowpassFilterAnalogBandwidth = AdcBandwidth(7)
    # print("band",band)
    APx.SignalPathSetup.References.AnalogInputReferences.Watts.Value = float(AnalogInput_Watters)
    # APx.SignalPathSetup.References.AnalogInputReferences.Watts.Unit = ohm
    APx.SignalPathSetup.References.AnalogOutputReferences.Watts.Value = float(AnalogOutput_Watters)
    # APx.SignalPathSetup.References.AnalogOutputReferences.Watts.Unit = ohm
    # input1 = APx.SignalPathSetup.InputSettings(APxInputSelection.Input1)
    # input1.Channels[0].Name = "Ch1"
    # input1.Channels[0].Sensitivity.Value = 0.011
    APx.SignalPathSetup.Level.Checked = True


def APxAddMeasurement_RMS(testcase_id,step_number,level):  # Run the sequence, which will run the Frequency Response measurement
    APx = APx500()
    APx.AddMeasurement(0, MeasurementType.AcousticResponse)#.Graphs.Add("RMS_Level")
    # APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, "1 dBrA");
    # APx.AcousticResponse.GeneratorWithPilot.Frequencies.Start.Value = 20;
    # APx.AcousticResponse.GeneratorWithPilot.Frequencies.Stop.Value = 20000;
    # # APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, "1 Vrms");
    # APx.AcousticResponse.GeneratorWithPilot.Durations.Sweep.Value = 1;

    # Check a couple results to be included in the active sequence
    APx.AcousticResponse.Level.YAxis.Unit = "dBrA"
    # APx.AcousticResponse.Phase.Checked = True#Phase
    # APx.AcousticResponse.ThdRatio.Checked = True#ThdRatio
    APx.AcousticResponse.Level.Checked = True#Level
    APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, f"{level}")
    #
    # # Add an export data sequence step to automatically export the smoothed data when the measurement is run in a sequence.
    # exportStep = APx.AcousticResponse.SequenceMeasurement.SequenceSteps.ExportResultDataSteps.Add()
    # exportStep.ResultName = "RMS Level"
    # exportStep.ExportSpecification = "All Points"
    # exportStep.FileName = "D://pjs\APx500 Python Example\RMSLevel.xlsx"
    # exportStep.Append = False
    time.sleep(1)
    APx.Sequence.Run()  #start Navigator 下面的run #    'Start the measurement APx.AcousticResponse.Start()?
    #time.sleep(1)

    # Check a couple results to be included in the active sequence

    # APx.FrequencyResponse.SelectorVisible = True  #测量的项目 True 包含在活动序列的结果
    #
    # APx.SignalPathSetup.Frequency.Checked = True
    #
    # APx.FrequencyResponse.Level.Checked = True
    # # APx.Sequence.Report.Checked = True
    # APx.FrequencyResponse.SequenceMeasurement.Run()
    # APx.SignalPathSetup.Level.Checked = True
    # #
    # APx.DeleteMeasurement(0, 4)
    # APx.AddMeasurement(0, MeasurementType.FrequencyResponse)
    # # APx.SignalPathSetup.SequenceMeasurement.Checked = True
    # APx.FrequencyResponse.SequenceMeasurement.Checked = True
    # APx.FrequencyResponse.SequenceMeasurement.Show()   #SequenceMeasurement 上面菜单栏Measurement的继承

    # APx.SignalPathSetup.SequenceMeasurement.Run()
    # APx.FrequencyResponse.SequenceMeasurement.Run()
    # APx.FrequencyResponse.Start()

    RMS_PATH = os.path.join(get_dll_path(), 'upload_file')



    # APx.SignalPathSetup.Level.Save(f"{RMS_PATH}" + f"{testcase_id}_{step_number}.png", GraphImageType.PNG)
    APx.AcousticResponse.Level.Save(RMS_PATH + f"/RMS_{testcase_id}_{step_number}.png", GraphImageType.PNG)  #右键的save 保存路径和类型
    APx.DeleteMeasurement(0, "Acoustic Response")




def APxGetData(): # Get results acquired in the last sequence run
    #ap_list,results_dictionary,OutputConnectorType, InputConnectorType, MeasurandType, ChannelCount, Frequency,
                          #Generate, AnalogInput_Watters, AnalogOutput_Watters
    global level_yvalues
    APx = APx500()

    APx.SignalPathSetup.SequenceMeasurement.Show()
    level_yvalues = APx.SignalPathSetup.Level.GetValues("dBrA")
    for i in range(len(level_yvalues)):
        print(level_yvalues[i])
    '''
    print("ap_list",ap_list)
    try:
        # APx.SignalPathSetup.SequenceMeasurement.Show()
        APxSignalPath_RMS(OutputConnectorType, InputConnectorType, MeasurandType, ChannelCount, Frequency,
                          Generate, AnalogInput_Watters, AnalogOutput_Watters)
        time.sleep(2)  #一定要在设置后得到值前时延 每次跳变的延时
        max_attempts = 4  # 最大尝试次数
        attempt = 0

        while attempt < max_attempts:
            attempt += 1
            level_yvalues = APx.SignalPathSetup.Level.GetValues("dBrA")

            # 验证数据有效性
            if any(value < -100 for value in level_yvalues):  # 检查是否满足阈值要求
                time.sleep(1)
                continue
            else:
                break
            # 每次尝试之间添加延时
        # 检查是否成功获取有效数据
        if attempt >= max_attempts:
            raise Exception(f"达到最大尝试次数{max_attempts}仍未获取到有效数据")
    except Exception as e:
        print(f"Get Level数据时发生错误“{e}")
    results = []
    for i in range(len(ap_list)):
        channel = extract_number(str(ap_list[i].keys()))
        # keys = ['status', 'details']
        # default_value = ''
        # print(channel)
        if 29 > channel > 16:
            APx.SignalPathSetup.UseOutputSwitcher = True

            channel_map = {
                17: SwitcherChannelSelection.Ch1,
                18: SwitcherChannelSelection.Ch2,
                19: SwitcherChannelSelection.Ch3,
                20: SwitcherChannelSelection.Ch4,
                21: SwitcherChannelSelection.Ch5,
                22: SwitcherChannelSelection.Ch6,
                23: SwitcherChannelSelection.Ch7,
                24: SwitcherChannelSelection.Ch8,
                25: SwitcherChannelSelection.Ch9,
                26: SwitcherChannelSelection.Ch10,
                27: SwitcherChannelSelection.Ch11,
                28: SwitcherChannelSelection.Ch12,
            }

            # 使用.get()方法安全地获取值，如果channel不在字典中，则返回None
            SwitcherChannel = channel_map.get(channel, None)

            # 'Set the Channel A selection for the switcher located at 0000 to Por t1
            APx.SignalPathSetup.OutputSwitcherConfiguration.SetChannelA(SwitcherAddress.Switcher0,
                                                                        SwitcherChannel)
            # 这个可能也是软件没有修改就默认原来项 none
            #APx.SignalPathSetup.OutputSwitcherConfiguration.SetChannelB(SwitcherAddress.Switcher0,
                                                                        #OutputSwitcherChannelBSelection.AllButChA)
            time.sleep(1)
            level_yvalues = APx.SignalPathSetup.Level.GetValues("dBrA")
            real_channel = channel
            channel = 1
        else:
            #APx.SignalPathSetup.UseOutputSwitcher = False  默认打开即可
            real_channel = channel

        match = re.search(r"≥(-?[0-9]+(?:\.[0-9]+)?)db", str(ap_list[i].values()))
        # print("match", match)
        # print("111111111")
        if match:
            # print("22222222222222")
            value_str = match.group(1).strip()
            # print("value_str")
            # print(value_str)
            try:
                value = float(value_str)
                #
                if level_yvalues[channel-1] >= value:
                    # print("channel", channel)
                    print("test value", value)
                    print("real_time value is", level_yvalues[channel - 1])
                    print("channel",real_channel,"is Pass")
                    # results_dictionary['name'] = f"testcase_id:{testcase_id} step_number:{step_number}"
                    additional_status = 'Pass'
                    results_dictionary['ap_status'] += additional_status
                    additional_details = f"Ch{channel} ≥ {value}db\n"
                    results_dictionary['ap_expected'] += additional_details
                    additional_received = f"Ch{channel} is {level_yvalues[channel-1]:.1f}db\n"
                    results_dictionary['ap_received'] += additional_received
                    results_dictionary['is_save_img'] = 0
                    # results.append(results_dictionary)
                else:
                    print("test value", value)
                    print("real_time value is", level_yvalues[channel - 1])
                    # results_dictionary['name'] = f"testcase_id:{testcase_id} step_number:{step_number}"
                    additional_status = 'Fail'
                    results_dictionary['ap_status'] += additional_status
                    additional_details = f"Ch{channel} ≥ {value}db\n"
                    results_dictionary['ap_expected'] += additional_details
                    additional_received = f"Ch{channel} is {level_yvalues[channel - 1]:.1f}db\n"
                    results_dictionary['ap_received'] += additional_received
                    results_dictionary['is_save_img'] = 0


                    # results.append(results_dictionary)
            except ValueError:
                return None
        else:
            match_1 = re.search(r"≤(-?[0-9]+(?:\.[0-9]+)?)db", str(ap_list[i].values()))
            print("match_1", match_1)
            if match_1:
                value_str = match_1.group(1).strip()
                try:
                    value = float(value_str)
                    # unittest.TestCase.assertTrue(level_yvalues[channel - 1], value)
                    if level_yvalues[channel-1] <= value: #第一次会在channel8后出现错误
                        print("channel", real_channel)
                        print("value is", level_yvalues[channel - 1])
                        print("channel", real_channel, "is Pass")
                        # results_dictionary['name'] = f"testcase_id:{testcase_id} step_number:{step_number}"
                        additional_status = 'Pass'
                        results_dictionary['ap_status'] += additional_status
                        additional_details = f"Ch{channel} <= {value}db"
                        # results_dictionary['ap_details'] += additional_details
                        results_dictionary['ap_expected'] += additional_details
                        additional_received = f"Ch{channel} is {level_yvalues[channel - 1]:.1f}db"
                        results_dictionary['ap_received'] += additional_received
                        results_dictionary['is_save_img'] = 0
                        # results.append(results_dictionary)
                    else:
                        print("channel", real_channel)
                        print("value is", level_yvalues[channel - 1])
                        # print("level_yvalues[channel-1]", level_yvalues[channel - 1])
                        print("channel", real_channel, "is Fail")
                        # results_dictionary['name'] = f"testcase_id:{testcase_id} step_number:{step_number}"
                        additional_status = 'Fail'
                        results_dictionary['ap_status'] += additional_status
                        additional_details = f"Ch{channel} <= {value}db"
                        # results_dictionary['ap_details'] += additional_details
                        results_dictionary['ap_expected'] += additional_details
                        additional_received = f"Ch{channel} is {level_yvalues[channel - 1]:.1f}"
                        results_dictionary['ap_received'] += additional_received
                        results_dictionary['is_save_img'] = 0
                        # results.append(results_dictionary)
                except ValueError:
                    return None


    print("results_ap",results_dictionary)

    return results_dictionary'''





        # print(match)

    # print("level_yvalues",level_yvalues)

    # print(len(level_yvalues))
    # for i in range(16):
    #     print("level_yvalues",level_yvalues[i])
def APxAddMeasurement_THD(testcase_id,step_number):  # Run the sequence, which will run the Frequency Response measurement
    APx = APx500()
    APx.AddMeasurement(0, MeasurementType.AcousticResponse)  # .Graphs.Add("RMS_Level")
    APx.AcousticResponse.ThdRatio.Checked = True  # ThdRatio
    APx.AcousticResponse.ThdRatio.YAxis.Unit = "%"
    time.sleep(1)
    APx.Sequence.Run()  #
    RMS_PATH = os.path.join(get_dll_path(), 'upload_file')

    # APx.SignalPathSetup.Level.Save(f"{RMS_PATH}" + f"{testcase_id}_{step_number}.png", GraphImageType.PNG)
    #APx.AcousticResponse.ThdRatio.Checked = True  # ThdRatio
    #APx.AcousticResponse.ThdRatio.YAxis.Unit = "%"


    APx.DeleteMeasurement(0, "Acoustic Response")


def APxAddMeasurement_Noise(testcase_id,step_number):  # Run the sequence, which will run the Frequency Response measurement
    APx = APx500()
    APx.AddMeasurement(0, MeasurementType.Noise)#.Graphs.Add("RMS_Level")
    # APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, "1 dBrA");
    # APx.AcousticResponse.GeneratorWithPilot.Frequencies.Start.Value = 20;
    # APx.AcousticResponse.GeneratorWithPilot.Frequencies.Stop.Value = 20000;
    # # APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, "1 Vrms");
    # APx.AcousticResponse.GeneratorWithPilot.Durations.Sweep.Value = 1;
    # Check a couple results to be included in the active sequence
    APx.Noise.Level.Checked = True  # Level
    APx.Noise.Level.Axis.Unit = "dBrA"
    # APx.AcousticResponse.Phase.Checked = True#Phase
    # APx.AcousticResponse.ThdRatio.Checked = True#ThdRatio
    APx.Noise.NoiseWeighting = WeightingFilterType(1) #wt_A
    time.sleep(2)
    RMS_PATH = os.path.join(get_dll_path(), 'upload_file')
    APx.Noise.Level.Save(RMS_PATH + f"/Noise_{testcase_id}_{step_number}.png", GraphImageType.PNG)
    APx.DeleteMeasurement(0,"Noise (RMS)")
def APxAddMeasurement_Signal():  # Run the sequence, which will run the Frequency Response measurement
    APx = APx500()
    APx.AddMeasurement(0, MeasurementType.SignalAcquisition)#.Graphs.Add("RMS_Level")
    # APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, "1 dBrA");
    # APx.AcousticResponse.GeneratorWithPilot.Frequencies.Start.Value = 20;
    # APx.AcousticResponse.GeneratorWithPilot.Frequencies.Stop.Value = 20000;
    # # APx.AcousticResponse.GeneratorWithPilot.Levels.Sweep.SetValue(OutputChannelIndex.Ch1, "1 Vrms");
    # APx.AcousticResponse.GeneratorWithPilot.Durations.Sweep.Value = 1;
    # Check a couple results to be included in the active sequence
    APx.SignalAcquisition.AcquiredWaveform.Checked = True  # Level
    #APx.Noise.Level.Axis.Unit = "dBrA"
    # APx.AcousticResponse.Phase.Checked = True#Phase
    # APx.AcousticResponse.ThdRatio.Checked = True#ThdRatio
    #APx.SignalAcquisition.Generator.Levels.SetValue(OutputChannelIndex.Ch1, "-25 dBFs")
    #类似于和音量一起设计增益
    #time.sleep(2)

    APx.SignalAcquisition.AcquisitionSeconds = 10.00

    APx.SignalAcquisition.Start()
    RMS_PATH = os.path.join(get_dll_path(), 'upload_file')
    APx.SignalAcquisition.AcquiredWaveform.Save(RMS_PATH + "/signal.png", GraphImageType.PNG)
    APx.DeleteMeasurement(0,"Signal Acquisition")

    #
    # # Add an export data sequence step to automatically export the smoothed data when the measurement is run in a sequence.
    # exportStep = APx.AcousticResponse.SequenceMeasurement.SequenceSteps.ExportResultDataSteps.Add()
    # exportStep.ResultName = "RMS Level"
    # exportStep.ExportSpecification = "All Points"
    # exportStep.FileName = "D://pjs\APx500 Python Example\RMSLevel.xlsx"
    # exportStep.Append = False
def monitor_channels():
    """
    每3秒读取通道的值，当值小于-70时才在控制台打印出来当前时间，
    并提示当前通道无输出。同一个通道只打印一次警告。
    """
    APx = APx500()
    
    # 确保APx500可见并初始化基本设置
    APx.Visible = True
    print("APx500设备已连接并初始化，开始监控通道值(按Ctrl+C停止)...")
    
    # 用于记录哪些通道已经触发过警告
    warned_channels = set()
    
    try:
        while True:
            # 获取当前时间
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]  # 精确到毫秒
            
            try:
                # 获取通道值
                level_yvalues = APx.SignalPathSetup.Level.GetValues("dBrA")
                
                # 检查每个通道的值
                for i, value in enumerate(level_yvalues):
                    channel_number = i + 1
                    
                    # 如果通道值小于-70且之前没有触发过警告
                    if value < -70 and channel_number not in warned_channels:
                        print(f"[{current_time}] 警告: 通道 {channel_number} 无输出，当前值: {value:.2f}dB")
                        # 将此通道加入已警告集合
                        warned_channels.add(channel_number)
                    
                    # 如果通道值恢复正常(≥-70)，则从已警告集合中移除
                    elif value >= -60 and channel_number in warned_channels:
                        print(f"[{current_time}] 恢复: 通道 {channel_number} 输出已恢复正常，当前值: {value:.2f}dB")
                        warned_channels.remove(channel_number)
                
            except Exception as e:
                print(f"[{current_time}] 获取通道值时发生错误: {str(e)}")
            
            # 等待1秒
            time.sleep(1)
    except KeyboardInterrupt:
        print("监控已停止")


def check_bluetooth_connection():
    """检测手机蓝牙连接状态"""
    try:
        phone = ADBPhoneController()
        status = phone.get_bluetooth_status()
        if status == "开启":
            # 尝试多种方法检查蓝牙连接状态
            connection_checks = [
                "shell dumpsys bluetooth_manager | grep 'mConnectionState'",
                "shell dumpsys bluetooth | grep 'Connected'",
                "shell hciconfig | grep 'UP RUNNING'"
            ]
            
            for check_cmd in connection_checks:
                try:
                    out, _ = phone.run_adb(check_cmd)
                    if "CONNECTED" in out or "Connected" in out or "UP RUNNING" in out:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 手机蓝牙已连接到设备")
                        return True
                except Exception as e:
                    pass
            
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 手机蓝牙已开启但未连接到设备")
            return False
        else:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 手机蓝牙未开启")
            return False
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 检测手机蓝牙连接时出错: {e}")
        return False


def play_audio_file(audio_path, duration=10):
    """播放手机指定路径的音频文件
    
    参数:
        audio_path: 音频文件路径（手机路径）
        duration: 播放时长（秒）
    """
    try:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始播放音频文件: {audio_path}")
        phone = ADBPhoneController()
        play_success = phone.play_audio(audio_path)
        if not play_success:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 音频播放启动失败")
            return False
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 音频播放中 ({duration}秒)...")
        time.sleep(duration)
        phone.stop_audio()
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 音频播放完成")
        return True
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 播放音频文件时出错: {e}")
        return False


def play_audio_and_check_channel(audio_path, audio_duration=30, check_threshold=-70, check_timeout=20, required_channels=16, pause_on_failure=False):
    """播放音频文件并并行检测通道输出
    
    参数:
        audio_path: 音频文件路径（手机路径）
        audio_duration: 音频播放时长（秒）
        check_threshold: 通道检测阈值，默认-70dB
        check_timeout: 通道检测超时时间，默认20秒
        required_channels: 需要检测的通道数量，默认16个
        pause_on_failure: 检测失败时是否暂停程序，默认True
    
    返回:
        (success: bool, channel_check_result: bool, failed_channels: list)
    """
    channel_check_result = False
    channel_check_done = threading.Event()
    phone = None
    level_yvalues = None
    failed_channels = []
    
    def check_channel_thread():
        nonlocal channel_check_result, level_yvalues, failed_channels
        try:
            time.sleep(2)
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始并行检测通道输出，阈值: {check_threshold}dB，超时: {check_timeout}秒，需要检测通道数: {required_channels}")
            APx = APx500()
            APx.Visible = True
            
            start_time = time.time()
            consecutive_failures = 0
            retry_count = 3
            retry_interval = 2
            
            while time.time() - start_time < check_timeout:
                try:
                    level_yvalues = APx.SignalPathSetup.Level.GetValues("dBrA")
                    
                    all_channels_ok = True
                    failed_channels = []
                    
                    for i in range(min(required_channels, len(level_yvalues))):
                        value = level_yvalues[i]
                        if value < check_threshold:
                            all_channels_ok = False
                            failed_channels.append(i+1)
                    
                    if all_channels_ok:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 所有 {required_channels} 个通道都有输出 ✓")
                        channel_check_result = True
                        channel_check_done.set()
                        return
                    else:
                        consecutive_failures += 1
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 通道 {failed_channels} 无输出 (低于阈值 {check_threshold}dB) - 第 {consecutive_failures}/{retry_count} 次检测")
                        
                        if consecutive_failures >= retry_count:
                            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 已连续检测 {retry_count} 次失败，确认为无输出")
                            channel_check_result = False
                            channel_check_done.set()
                            return
                        else:
                            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 等待 {retry_interval} 秒后重新检测...")
                            time.sleep(retry_interval)
                    
                except Exception as e:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 读取通道值时出错: {e}")
                    time.sleep(1)
            
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 超时：未检测到所有通道输出")
            channel_check_result = False
            channel_check_done.set()
        except Exception as e:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 通道检测线程出错: {e}")
            channel_check_result = False
            channel_check_done.set()
    
    try:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始播放音频文件: {audio_path}")
        phone = ADBPhoneController()
        
        # 确保蓝牙开启
        bluetooth_status = phone.get_bluetooth_status()
        if bluetooth_status != "开启":
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 蓝牙未开启，尝试开启蓝牙...")
            phone.open_bluetooth()
            time.sleep(3)  # 等待蓝牙开启
        
        # 播放音频（不再严格要求蓝牙连接）
        play_success = phone.play_audio(audio_path)
        if not play_success:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ❌ 音频播放启动失败")
            return False, False
        
        # 启动通道检测线程
        check_thread = threading.Thread(target=check_channel_thread, daemon=True)
        check_thread.start()
        
        # 等待播放完成
        check_thread.join(timeout=audio_duration)
        
        # 停止音频播放
        if phone:
            phone.stop_audio()
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ⏹️ 已停止音频播放")
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 音频播放完成")
        
        # 处理暂停逻辑
        if not channel_check_result and pause_on_failure:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 检测到通道输出异常，程序已暂停，按回车键继续...")
            if level_yvalues:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 通道详情:")
                for i in range(min(required_channels, len(level_yvalues))):
                    value = level_yvalues[i]
                    status = "✓" if value >= check_threshold else "✗"
                    print(f"  通道 {i+1}: {value:.2f}dB {status}")
            input()
        
        if channel_check_done.is_set():
            return True, channel_check_result, failed_channels
        else:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 通道检测超时（音频播放结束仍未完成检测）")
            # 超时也需要暂停
            if pause_on_failure:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 检测到通道输出异常，程序已暂停，按回车键继续...")
                input()
            return True, False, failed_channels
            
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 播放音频文件时出错: {e}")
        if phone:
            try:
                phone.stop_audio()
            except:
                pass
        return False, False, []


def check_channel_output(threshold=-70, timeout=10, required_channels=16, pause_on_failure=False, retry_count=3, retry_interval=1):
    """检测通道是否有输出，超时时间timeout秒
    
    参数:
        threshold: 阈值，默认-70dB
        timeout: 超时时间，默认10秒
        required_channels: 需要检测的通道数量，默认16个
        pause_on_failure: 检测失败时是否暂停程序，默认True
        retry_count: 检测失败时的重试次数，默认3次
        retry_interval: 重试间隔时间（秒），默认1秒False
    """
    APx = APx500()
    APx.Visible = True
    
    start_time = time.time()
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始检测通道输出，阈值: {threshold}dB，超时: {timeout}秒，需要检测通道数: {required_channels}")
    
    consecutive_failures = 0
    
    while time.time() - start_time < timeout:
        try:
            level_yvalues = APx.SignalPathSetup.Level.GetValues("dBrA")
            
            all_channels_ok = True
            failed_channels = []
            
            for i in range(min(required_channels, len(level_yvalues))):
                value = level_yvalues[i]
                if value < threshold:
                    all_channels_ok = False
                    failed_channels.append(i+1)
            
            if all_channels_ok:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 所有 {required_channels} 个通道都有输出 ✓")
                return True
            else:
                consecutive_failures += 1
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 通道 {failed_channels} 无输出 (低于阈值 {threshold}dB) - 第 {consecutive_failures}/{retry_count} 次检测")
                
                if consecutive_failures >= retry_count:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 已连续检测 {retry_count} 次失败，确认为无输出")
                    
                    if pause_on_failure:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 检测到通道输出异常，程序已暂停，按回车键继续...")
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 通道详情:")
                        for i in range(min(required_channels, len(level_yvalues))):
                            value = level_yvalues[i]
                            status = "✓" if value >= threshold else "✗"
                            print(f"  通道 {i+1}: {value:.2f}dB {status}")
                        input()
                    
                    return False
                else:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 等待 {retry_interval} 秒后重新检测...")
                    time.sleep(retry_interval)
                
        except Exception as e:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 读取通道值时出错: {e}")
            time.sleep(1)
    
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 超时：未检测到所有通道输出")
    return False


def power_on_12v(power_supply, voltage=14.4, current=20.0, wait_time=10):
    """控制电源上电12V并等待指定时间"""
    try:
        from IT6722A import set_voltage, set_current, power_on
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 设置电源电压: {voltage}V，电流: {current}A")
        set_voltage(power_supply, voltage)
        set_current(power_supply, current)
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 打开电源输出...")
        power_on(power_supply)
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 等待 {wait_time} 秒...")
        time.sleep(wait_time)
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 电源上电完成")
        return True
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 电源上电时出错: {e}")
        return False


def power_off(power_supply, wait_time=10):
    """关闭电源并等待指定时间"""
    try:
        from IT6722A import power_off_output
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 关闭电源输出...")
        power_off_output(power_supply)
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 等待 {wait_time} 秒...")
        time.sleep(wait_time)
        
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 电源关闭完成")
        return True
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 关闭电源时出错: {e}")
        return False


def automated_test_loop(power_supply_address='USB0::0x2EC7::0x6700::802259073787270118::INSTR', 
                       audio_file_path='/sdcard/test/1kHz.wav', 
                       max_cycles=10):
    """
    自动化测试循环（使用手机蓝牙播放音频）
    
    参数:
        power_supply_address: 电源地址
        audio_file_path: 手机音频文件路径（手机里的绝对路径）
        max_cycles: 最大循环次数，0表示无限循环
    """
    from IT6722A import connect_power_supply
    
    cycle_count = 0
    pass_count = 0
    fail_count = 0
    
    test_results = {
        'total': 0,
        'pass': 0,
        'fail': 0,
        'fail_details': [],
        'step_failures': {
            'step1_power_on': [],
            'step2_bluetooth': [],
            'step3_audio_play': [],
            'step4_channel_output': [],
            'step5_power_off': []
        }
    }
    
    try:
        print("="*60)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始自动化测试循环")
        print(f"电源地址: {power_supply_address}")
        print(f"音频文件路径: {audio_file_path}")
        print(f"最大循环次数: {max_cycles if max_cycles > 0 else '无限'}")
        print("="*60)
        
        power_supply = connect_power_supply(power_supply_address)
        
        while max_cycles == 0 or cycle_count < max_cycles:
            cycle_count += 1
            test_results['total'] = cycle_count
            print(f"\n{'='*60}")
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始第 {cycle_count} 次测试循环")
            print(f"{'='*60}")
            
            cycle_success = True
            fail_reason = ""
            
            try:
                step1_success = power_on_12v(power_supply, voltage=12.0, current=20.0, wait_time=5)
                if not step1_success:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤1失败: 电源上电失败")
                    test_results['step_failures']['step1_power_on'].append(cycle_count)
                    cycle_success = False
                    fail_reason = "电源上电失败"
                
                if cycle_success:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 等待设备唤醒...")
                    time.sleep(2)
                    
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤2: 检测蓝牙状态...")
                    bluetooth_available = False
                    max_bluetooth_attempts = 15
                    bluetooth_attempt = 0
                    
                    while bluetooth_attempt < max_bluetooth_attempts and not bluetooth_available:
                        bluetooth_attempt += 1
                        try:
                            phone = ADBPhoneController()
                            bluetooth_status = phone.get_bluetooth_status()
                            if bluetooth_status == "开启":
                                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 手机蓝牙已开启")
                                bluetooth_available = True
                            else:
                                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 手机蓝牙未开启，尝试开启...")
                                phone.open_bluetooth()
                                time.sleep(2)
                        except Exception as e:
                            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 检测蓝牙状态时出错: {e}")
                        
                        if not bluetooth_available:
                            time.sleep(1)
                    
                    if not bluetooth_available:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤2失败: 蓝牙未在 {max_bluetooth_attempts} 秒内开启")
                        test_results['step_failures']['step2_bluetooth'].append(cycle_count)
                        cycle_success = False
                        fail_reason = f"蓝牙未在 {max_bluetooth_attempts} 秒内开启"
                        power_off(power_supply, wait_time=5)
                
                if cycle_success:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤3: 播放音频文件并并行检测通道输出...")
                    play_success, channel_check_success, failed_channels = play_audio_and_check_channel(
                        audio_file_path, 
                        audio_duration=30, 
                        check_threshold=-70, 
                        check_timeout=20, 
                        required_channels=16
                    )
                    
                    if not play_success:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤3失败: 音频播放失败")
                        test_results['step_failures']['step3_audio_play'].append(cycle_count)
                        cycle_success = False
                        fail_reason = "音频播放失败"
                        power_off(power_supply, wait_time=5)
                    elif not channel_check_success:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤4失败: 未检测到通道输出")
                        test_results['step_failures']['step4_channel_output'].append(cycle_count)
                        cycle_success = False
                        fail_reason = f"未检测到通道输出 (通道 {failed_channels} 无输出)"
                        power_off(power_supply, wait_time=5)
                    else:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤3&4成功: 音频播放完成且检测到通道输出")
                
                if cycle_success:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤5: 关闭电源...")
                    step5_success = power_off(power_supply, wait_time=5)
                    if not step5_success:
                        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 步骤5失败: 关闭电源失败")
                        test_results['step_failures']['step5_power_off'].append(cycle_count)
                        cycle_success = False
                        fail_reason = "关闭电源失败"
                
                if cycle_success:
                    test_results['pass'] += 1
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 第 {cycle_count} 次测试循环完成 ✓")
                else:
                    test_results['fail'] += 1
                    test_results['fail_details'].append({
                        'cycle': cycle_count,
                        'reason': fail_reason
                    })
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 第 {cycle_count} 次测试循环失败 ✗")
                
            except Exception as e:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 测试循环中发生错误: {e}")
                test_results['fail'] += 1
                test_results['fail_details'].append({
                    'cycle': cycle_count,
                    'reason': f"异常: {str(e)}"
                })
                try:
                    power_off(power_supply, wait_time=5)
                except:
                    pass
        
        print(f"\n{'='*60}")
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 自动化测试循环结束")
        print(f"{'='*60}")
        print(f"\n{'='*60}")
        print(f"测试结果汇总报告")
        print(f"{'='*60}")
        print(f"总测试次数: {test_results['total']}")
        print(f"通过次数: {test_results['pass']} ✓")
        print(f"失败次数: {test_results['fail']} ✗")
        print(f"通过率: {(test_results['pass'] / test_results['total'] * 100):.2f}%")
        
        if test_results['fail'] > 0:
            print(f"\n{'='*60}")
            print(f"失败详情")
            print(f"{'='*60}")
            for i, detail in enumerate(test_results['fail_details'], 1):
                print(f"{i}. 第 {detail['cycle']} 次测试失败: {detail['reason']}")
            
            print(f"\n{'='*60}")
            print(f"各步骤失败统计")
            print(f"{'='*60}")
            print(f"步骤1 - 电源上电失败: {len(test_results['step_failures']['step1_power_on'])} 次")
            if test_results['step_failures']['step1_power_on']:
                print(f"  失败循环: {test_results['step_failures']['step1_power_on']}")
            
            print(f"步骤2 - 蓝牙连接失败: {len(test_results['step_failures']['step2_bluetooth'])} 次")
            if test_results['step_failures']['step2_bluetooth']:
                print(f"  失败循环: {test_results['step_failures']['step2_bluetooth']}")
            
            print(f"步骤3 - 音频播放失败: {len(test_results['step_failures']['step3_audio_play'])} 次")
            if test_results['step_failures']['step3_audio_play']:
                print(f"  失败循环: {test_results['step_failures']['step3_audio_play']}")
            
            print(f"步骤4 - 通道输出检测失败: {len(test_results['step_failures']['step4_channel_output'])} 次")
            if test_results['step_failures']['step4_channel_output']:
                print(f"  失败循环: {test_results['step_failures']['step4_channel_output']}")
            
            print(f"步骤5 - 电源关闭失败: {len(test_results['step_failures']['step5_power_off'])} 次")
            if test_results['step_failures']['step5_power_off']:
                print(f"  失败循环: {test_results['step_failures']['step5_power_off']}")
        
        print(f"{'='*60}")
        
        power_supply.close()
        
    except KeyboardInterrupt:
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 用户中断测试")
        print(f"\n{'='*60}")
        print(f"测试结果汇总报告（中断）")
        print(f"{'='*60}")
        print(f"总测试次数: {test_results['total']}")
        print(f"通过次数: {test_results['pass']} ✓")
        print(f"失败次数: {test_results['fail']} ✗")
        if test_results['total'] > 0:
            print(f"通过率: {(test_results['pass'] / test_results['total'] * 100):.2f}%")
        print(f"{'='*60}")
        try:
            power_supply.close()
        except:
            pass
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 自动化测试循环发生严重错误: {e}")
        try:
            power_supply.close()
        except:
            pass


if __name__ == '__main__':

    flag_save_rms_image = 0

    print("请选择运行模式:")
    print("1. 通道监控模式")
    print("2. 自动化测试循环模式")
    
    choice = input("请输入选择 (1 或 2): ").strip()
    
    if choice == '1':
        print("开始监控通道值，按Ctrl+C停止...")
        monitor_channels()
    elif choice == '2':
        audio_file_path = input("请输入手机音频文件路径 (默认: /sdcard/test/1kHz.wav): ").strip()
        if not audio_file_path:
            audio_file_path = '/sdcard/test/test.wav'
        
        max_cycles_input = input("请输入最大循环次数 (0表示无限循环，默认: 0): ").strip()
        max_cycles = int(max_cycles_input) if max_cycles_input.isdigit() else 0
        
        print(f"\n{'='*60}")
        print(f"注意：请确保手机已连接ADB并开启USB调试")
        print(f"手机音频路径: {audio_file_path}")
        print(f"请将音频文件上传到手机指定路径")
        print(f"{'='*60}\n")
        
        automated_test_loop(audio_file_path=audio_file_path, max_cycles=max_cycles)
    else:
        print("无效选择，默认启动通道监控模式...")
        monitor_channels()
