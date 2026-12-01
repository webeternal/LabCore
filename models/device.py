from abc import ABC, abstractmethod


class Device(ABC):
    def __init__(self, id, name, created_at):
        self.__id = id
        self.__name = name
        self.__created_at = created_at

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_created_at(self):
        return self.__created_at

    @abstractmethod
    def get_devices(self):
        pass

    @abstractmethod
    def create_device(self):
        pass

    @abstractmethod
    def update_device(self):
        pass

    @abstractmethod
    def delete_device(self):
        pass


class LabSensorDevice(Device):
    __lab_name = "IASBS Lab"
    __founded_at = 2010

    def __init__(self, id, name, created_at, location, status):
        super().__init__(id, name, created_at)
        self.location = location
        self.status = status
        
        
    def get_devices(self):
        pass #TODO: INSERT DB FUNCTION

    
    def create_device(self):
        pass #TODO: INSERT DB FUNCTION

    
    def update_device(self):
        pass #TODO: INSERT DB FUNCTION

    
    def delete_device(self):
        pass #TODO: INSERT DB FUNCTION

    def display_sensor_device_info(self):
        return f"{self.__location} - {self.__status}"

    @classmethod
    def lab_info(cls):
        return f"{cls.__lab_name}, founded at year {cls.__founded_at}"
