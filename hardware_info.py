import wmi
import psutil
import platform
import datetime


class HardwareInfo:
    def __init__(self):
        self.c = wmi.WMI()
    
    def get_model_info(self):
        """获取型号信息"""
        try:
            bios = self.c.Win32_BIOS()[0]
            base_board = self.c.Win32_BaseBoard()[0]
            manufacturer = base_board.Manufacturer or bios.Manufacturer or "未知"
            product = base_board.Product or bios.Version or "未知"
            return f"{manufacturer} {product}"
        except:
            return "未知"
    
    def get_system_info(self):
        """获取系统信息"""
        try:
            # 获取 Windows 版本名称（家庭版、专业版等）
            import winreg
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                    r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
                edition = winreg.QueryValueEx(key, "EditionID")[0]
                display_name = winreg.QueryValueEx(key, "ProductName")[0]
                
                # 简化显示名称
                if "Windows 10" in display_name:
                    edition_map = {
                        "Core": "家庭版",
                        "Home": "家庭版",
                        "Professional": "专业版",
                        "Pro": "专业版",
                        "Enterprise": "企业版",
                        "Education": "教育版",
                        "Workstations": "工作站版"
                    }
                    for key_word, cn_name in edition_map.items():
                        if key_word.lower() in edition.lower():
                            display_name = f"Windows 10 {cn_name}"
                            break
                elif "Windows 11" in display_name:
                    edition_map = {
                        "Core": "家庭版",
                        "Home": "家庭版",
                        "Professional": "专业版",
                        "Pro": "专业版",
                        "Enterprise": "企业版",
                        "Education": "教育版",
                        "Workstations": "工作站版"
                    }
                    for key_word, cn_name in edition_map.items():
                        if key_word.lower() in edition.lower():
                            display_name = f"Windows 11 {cn_name}"
                            break
            except:
                display_name = platform.platform()
            
            architecture = platform.machine()
            return f"{display_name} {architecture}"
        except:
            return "未知"
    
    def get_uptime(self):
        """获取运行时间"""
        try:
            boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
            uptime = datetime.datetime.now() - boot_time
            days = uptime.days
            hours, remainder = divmod(uptime.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            return f"{days}天{hours}小时{minutes}分钟{seconds}秒"
        except:
            return "未知"
    
    def get_cpu_info(self):
        """获取处理器信息"""
        try:
            cpu = self.c.Win32_Processor()[0]
            cores = cpu.NumberOfCores or 1
            logical = cpu.NumberOfLogicalProcessors or cores
            return f"{cpu.Name.strip()} ({cores}核 {logical}线程)"
        except:
            return "未知"
    
    def get_motherboard_info(self):
        """获取主板信息"""
        try:
            base_board = self.c.Win32_BaseBoard()[0]
            manufacturer = base_board.Manufacturer or "未知"
            product = base_board.Product or "未知"
            return f"{manufacturer} {product}"
        except:
            return "未知"
    
    def get_memory_info(self):
        """获取内存信息"""
        try:
            memory_modules = self.c.Win32_PhysicalMemory()
            total_capacity = 0
            memory_details = []
            for module in memory_modules:
                capacity = int(module.Capacity) / (1024**3)
                total_capacity += capacity
                speed = module.Speed or 0
                manufacturer = module.Manufacturer or ""
                memory_details.append(f"{manufacturer} {int(capacity)}GB {speed}MHz")
            
            if len(memory_details) > 0:
                detail_str = " + ".join(memory_details)
                return f"{detail_str} ({int(total_capacity)}GB)"
            return "未知"
        except:
            return "未知"
    
    def get_gpu_info(self):
        """获取显卡信息"""
        gpu_list = []
        detected_gpus = set()
        
        # 1. 使用 pynvml 获取 NVIDIA 显卡信息
        try:
            from pynvml import nvmlInit, nvmlShutdown, nvmlDeviceGetCount, nvmlDeviceGetHandleByIndex, nvmlDeviceGetName, nvmlDeviceGetMemoryInfo
            nvmlInit()
            device_count = nvmlDeviceGetCount()
            
            for i in range(device_count):
                handle = nvmlDeviceGetHandleByIndex(i)
                name = nvmlDeviceGetName(handle)
                if isinstance(name, bytes):
                    name = name.decode('utf-8')
                memory_info = nvmlDeviceGetMemoryInfo(handle)
                total_ram = memory_info.total
                if isinstance(total_ram, bytes):
                    total_ram = int.from_bytes(total_ram, 'little')
                vram_gb = int(total_ram) // (1024**3)
                gpu_info = f"{name} ({vram_gb}GB)"
                gpu_list.append(gpu_info)
                detected_gpus.add(name.lower())
            
            nvmlShutdown()
        except:
            pass
        
        # 2. 使用 WMI 获取所有显卡（包括 AMD/Intel/核显）
        try:
            gpus = self.c.Win32_VideoController()
            for gpu in gpus:
                name = gpu.Name or "未知"
                if name.lower() in detected_gpus:
                    continue  # 跳过已检测的 NVIDIA 显卡
                
                # 尝试获取显存容量
                vram_text = ""
                try:
                    adapter_ram = gpu.AdapterRAM
                    if adapter_ram is not None and adapter_ram > 0:
                        vram_gb = int(adapter_ram) // (1024**3)
                        if vram_gb > 0:
                            vram_text = f" ({vram_gb}GB)"
                        else:
                            vram_mb = int(adapter_ram) // (1024**2)
                            if vram_mb > 0:
                                vram_text = f" ({vram_mb}MB)"
                except:
                    pass
                
                gpu_list.append(f"{name}{vram_text}")
                detected_gpus.add(name.lower())
            
            return "\n".join(gpu_list) if gpu_list else "未知"
        except:
            return "\n".join(gpu_list) if gpu_list else "未知"
    
    def get_monitor_info(self):
        """获取显示器信息"""
        try:
            monitor_list = []
            
            # 尝试从 Win32_VideoController 获取分辨率和刷新率
            try:
                for video in self.c.Win32_VideoController():
                    if video.CurrentHorizontalResolution and video.CurrentVerticalResolution:
                        resolution = f"{video.CurrentHorizontalResolution}x{video.CurrentVerticalResolution}"
                        refresh_rate = video.CurrentRefreshRate or 60
                        
                        # 尝试获取显示器型号
                        monitor_name = "未知"
                        try:
                            # 从注册表或 PnP 信息获取显示器型号
                            import winreg
                            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                                r"SYSTEM\CurrentControlSet\Enum\DISPLAY", 0, winreg.KEY_READ)
                            for i in range(winreg.QueryInfoKey(key)[0]):
                                subkey_name = winreg.EnumKey(key, i)
                                try:
                                    subkey = winreg.OpenKey(key, subkey_name)
                                    friendly_name = winreg.QueryValueEx(subkey, "FriendlyName")[0]
                                    if friendly_name:
                                        monitor_name = friendly_name
                                        break
                                except:
                                    continue
                            
                            # 尝试从 Win32_DesktopMonitor 获取
                            if monitor_name == "未知":
                                monitors = self.c.Win32_DesktopMonitor()
                                for m in monitors:
                                    if m.MonitorType and m.MonitorType != "未知":
                                        monitor_name = m.MonitorType
                                        break
                        except:
                            pass
                        
                        info = f"{resolution}@{refresh_rate}Hz"
                        if monitor_name != "未知":
                            info = f"{monitor_name} ({info})"
                        monitor_list.append(info)
            except:
                pass
            
            # 如果上面没获取到，尝试其他方法
            if not monitor_list:
                try:
                    monitors = self.c.Win32_DesktopMonitor()
                    for monitor in monitors:
                        name = monitor.Name or monitor.MonitorType or "未知"
                        if name != "未知":
                            monitor_list.append(name)
                except:
                    pass
            
            if not monitor_list:
                try:
                    from ctypes import windll
                    user32 = windll.user32
                    num_monitors = user32.GetSystemMetrics(0)
                    if num_monitors > 0:
                        monitor_list.append(f"显示器 ({num_monitors} 个)")
                except:
                    pass
            
            return "\n".join(monitor_list) if monitor_list else "未知"
        except:
            return "未知"
    
    def get_disk_info(self):
        """获取磁盘信息"""
        try:
            disks = self.c.Win32_DiskDrive()
            disk_list = []
            for disk in disks:
                model = disk.Model or "未知"
                size = int(disk.Size) / (1024**3)
                disk_list.append(f"{model} ({size:.0f}GB)")
            return "\n".join(disk_list) if disk_list else "未知"
        except:
            return "未知"
    
    def get_audio_info(self):
        """获取声卡信息"""
        try:
            audio = self.c.Win32_SoundDevice()
            audio_list = []
            for device in audio:
                name = device.Name or "未知"
                audio_list.append(name)
            return "\n".join(audio_list) if audio_list else "未知"
        except:
            return "未知"
    
    def get_network_info(self):
        """获取网卡信息"""
        try:
            nics = self.c.Win32_NetworkAdapter()
            nic_list = []
            for nic in nics:
                if nic.NetEnabled and nic.PhysicalAdapter:
                    name = nic.Name or "未知"
                    nic_list.append(name)
            return "\n".join(nic_list) if nic_list else "未知"
        except:
            return "未知"
    
    def get_all_info(self):
        """获取所有硬件信息"""
        return {
            "model": self.get_model_info(),
            "system": self.get_system_info(),
            "uptime": self.get_uptime(),
            "cpu": self.get_cpu_info(),
            "motherboard": self.get_motherboard_info(),
            "memory": self.get_memory_info(),
            "gpu": self.get_gpu_info(),
            "monitor": self.get_monitor_info(),
            "disk": self.get_disk_info(),
            "audio": self.get_audio_info(),
            "network": self.get_network_info()
        }


if __name__ == "__main__":
    hw = HardwareInfo()
    info = hw.get_all_info()
    
    print("=" * 50)
    print("硬件信息")
    print("=" * 50)
    print(f"型号信息：{info['model']}")
    print(f"系统信息：{info['system']}")
    print(f"运行时间：{info['uptime']}")
    print("-" * 50)
    print(f"处理器：{info['cpu']}")
    print(f"主板：{info['motherboard']}")
    print(f"内存：{info['memory']}")
    print(f"显卡：{info['gpu']}")
    print(f"显示器：{info['monitor']}")
    print(f"磁盘：{info['disk']}")
    print(f"声卡：{info['audio']}")
    print(f"网卡：{info['network']}")
    print("=" * 50)
