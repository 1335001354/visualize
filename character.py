class Character:
    """
    角色类
    包含7种资源的初始化和管理功能
    """
    
    def __init__(self, name="角色"):
        """
        初始化角色
        
        Args:
            name (str): 角色名称
        """
        self.name = name
        
        # 初始化7种资源，均为0
        self.resources = {
            "改造芯片": 0,
            "特征筛选芯片": 0,
            "算力": 0,
            "定制许可证": 0,
            "义体元件": 0,
            "义体零件": 0,
            "超轻型合金": 0
        }
    
    def get_resource(self, resource_name):
        """
        获取指定资源的数量
        
        Args:
            resource_name (str): 资源名称
            
        Returns:
            int: 资源数量
        """
        if resource_name not in self.resources:
            raise ValueError(f"未知的资源类型: {resource_name}")
        
        return self.resources[resource_name]
    
    def set_resource(self, resource_name, amount):
        """
        设置指定资源的数量
        
        Args:
            resource_name (str): 资源名称
            amount (int): 资源数量
        """
        if resource_name not in self.resources:
            raise ValueError(f"未知的资源类型: {resource_name}")
        
        if amount < 0:
            raise ValueError(f"资源数量不能为负数: {amount}")
        
        self.resources[resource_name] = amount
    
    def add_resource(self, resource_name, amount):
        """
        增加指定资源的数量
        
        Args:
            resource_name (str): 资源名称
            amount (int): 增加的数量
        """
        if resource_name not in self.resources:
            raise ValueError(f"未知的资源类型: {resource_name}")
        
        current_amount = self.resources[resource_name]
        new_amount = current_amount + amount
        
        if new_amount < 0:
            raise ValueError(f"资源数量不能为负数: {new_amount}")
        
        self.resources[resource_name] = new_amount
    
    def consume_resource(self, resource_name, amount):
        """
        消耗指定资源的数量
        
        Args:
            resource_name (str): 资源名称
            amount (int): 消耗的数量
            
        Returns:
            bool: 是否成功消耗
        """
        if resource_name not in self.resources:
            raise ValueError(f"未知的资源类型: {resource_name}")
        
        if amount < 0:
            raise ValueError(f"消耗数量不能为负数: {amount}")
        
        current_amount = self.resources[resource_name]
        if current_amount < amount:
            return False  # 资源不足
        
        self.resources[resource_name] = current_amount - amount
        return True
    
    def has_resource(self, resource_name, amount):
        """
        检查是否有足够的指定资源
        
        Args:
            resource_name (str): 资源名称
            amount (int): 需要的数量
            
        Returns:
            bool: 是否有足够的资源
        """
        if resource_name not in self.resources:
            raise ValueError(f"未知的资源类型: {resource_name}")
        
        return self.resources[resource_name] >= amount
    
    def get_all_resources(self):
        """
        获取所有资源的字典
        
        Returns:
            dict: 所有资源的字典
        """
        return self.resources.copy()
    
    def get_resource_summary(self):
        """
        获取资源摘要信息
        
        Returns:
            str: 资源摘要字符串
        """
        summary = f"{self.name}的资源情况:\n"
        for resource_name, amount in self.resources.items():
            summary += f"  {resource_name}: {amount}\n"
        return summary
    
    def reset_resources(self):
        """
        重置所有资源为0
        """
        for resource_name in self.resources:
            self.resources[resource_name] = 0
    
    def __str__(self):
        """返回角色的字符串表示"""
        return f"{self.name}({', '.join([f'{k}:{v}' for k, v in self.resources.items()])})"
    
    def __repr__(self):
        """返回角色的详细字符串表示"""
        return f"Character(name='{self.name}', resources={self.resources})"


# 使用示例
if __name__ == "__main__":
    # 创建角色
    character = Character("赛博朋克")
    print(f"创建角色: {character}")
    
    # 显示初始资源
    print("\n初始资源:")
    print(character.get_resource_summary())
    
    # 添加一些资源
    character.add_resource("改造芯片", 5)
    character.add_resource("算力", 100)
    character.add_resource("义体元件", 3)
    
    print("\n添加资源后:")
    print(character.get_resource_summary())
    
    # 检查资源
    print(f"\n是否有5个改造芯片: {character.has_resource('改造芯片', 5)}")
    print(f"是否有10个改造芯片: {character.has_resource('改造芯片', 10)}")
    
    # 消耗资源
    if character.consume_resource("改造芯片", 2):
        print("成功消耗2个改造芯片")
    else:
        print("改造芯片不足")
    
    print("\n消耗资源后:")
    print(character.get_resource_summary())
    
    # 获取特定资源
    print(f"\n当前算力: {character.get_resource('算力')}")
    
    # 设置资源
    character.set_resource("超轻型合金", 50)
    print(f"\n设置超轻型合金后: {character.get_resource('超轻型合金')}") 