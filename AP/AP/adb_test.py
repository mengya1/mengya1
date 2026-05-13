import subprocess
import time

class ADBPhoneController:
    def __init__(self):
        # 检查ADB是否连接设备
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
                encoding='utf-8'
            )
            return result.stdout.strip(), result.stderr.strip()
        except Exception as e:
            return "", str(e)

    def check_adb_connection(self):
        """检查ADB设备连接"""
        out, err = self.run_adb("devices")
        if "device" in out and len(out.splitlines()) > 1:
            print("✅ ADB 设备已连接")
        else:
            print("❌ 未检测到ADB设备，请检查USB调试")
            raise Exception("ADB设备未连接")

    # ==================== 蓝牙控制 ====================
    def get_bluetooth_status(self):
        """获取蓝牙当前状态"""
        out, _ = self.run_adb("shell settings get global bluetooth_on")
        return "开启" if out == "1" else "关闭"

    def open_bluetooth(self):
        """开启蓝牙"""
        self.run_adb("shell settings put global bluetooth_on 1")
        time.sleep(1)
        print(f"🔵 蓝牙已：{self.get_bluetooth_status()}")

    def close_bluetooth(self):
        """关闭蓝牙"""
        self.run_adb("shell settings put global bluetooth_on 0")
        time.sleep(1)
        print(f"🔵 蓝牙已：{self.get_bluetooth_status()}")

    # ==================== 音频播放控制 ====================
    def play_audio(self, phone_audio_path):
        """
        播放手机本地音频
        :param phone_audio_path: 手机里的音频绝对路径
        例：/sdcard/Music/test.mp3
        """
        # Android系统自带音频播放命令（无需ROOT）
        cmd = f'shell am start -a android.intent.action.VIEW -d file://"{phone_audio_path}" -t audio/*'
        self.run_adb(cmd)
        print(f"▶️ 开始播放：{phone_audio_path}")

    def stop_audio(self):
        """停止音乐播放"""
        self.run_adb("shell am force-stop com.android.music")
        self.run_adb("shell pkill -f media.player")
        print("⏹️ 已停止音频播放")


# ==================== 使用示例 ====================
if __name__ == '__main__':
    phone = ADBPhoneController()

    # 1. 蓝牙操作
    print("当前蓝牙状态：", phone.get_bluetooth_status())
    phone.open_bluetooth()   # 开启
    # phone.close_bluetooth() # 关闭

    # 2. 播放手机固定路径音频
    # 替换成你手机里的真实音频路径！！！
    AUDIO_PATH = "/sdcard/test/test.wav"
    phone.play_audio(AUDIO_PATH)

    # 3. 5秒后停止播放
    time.sleep(5)
    phone.stop_audio()