class Equipment:
    """
    装备类
    属性：
    - position: 位置编号 (1-6)
    - level: 装备等级 (0-1000)
    - sub_stat_count: 副词条数量 (1-4)
    - sub_stats: 副词条列表，每个副词条有等级 (1-5)
    """
    
    def __init__(self, position, level, sub_stat_count):
        """
        初始化装备
        
        Args:
            position (int): 位置编号 (1-6)
            level (int): 装备等级 (0-1000)
            sub_stat_count (int): 副词条数量 (1-4)
        """
        # 验证位置编号
        if not 1 <= position <= 6:
            raise ValueError("位置编号必须在1-6之间")
        self.position = position
        
        # 验证装备等级
        if not 0 <= level <= 1000:
            raise ValueError("装备等级必须在0-1000之间")
        self.level = level
        
        # 验证副词条数量
        if not 1 <= sub_stat_count <= 4:
            raise ValueError("副词条数量必须在1-4之间")
        self.sub_stat_count = sub_stat_count
        
        # 创建副词条列表，默认为0
        self.sub_stats = [0] * sub_stat_count
    
    def set_sub_stat_level(self, index, level):
        """
        设置指定索引的副词条等级
        
        Args:
            index (int): 副词条索引 (0 到 sub_stat_count-1)
            level (int): 副词条等级 (1-5)
        """
        if not 0 <= index < self.sub_stat_count:
            raise ValueError(f"副词条索引必须在0到{self.sub_stat_count-1}之间")
        
        if not 1 <= level <= 5:
            raise ValueError("副词条等级必须在1-5之间")
        
        self.sub_stats[index] = level
    
    def get_sub_stat_level(self, index):
        """
        获取指定索引的副词条等级
        
        Args:
            index (int): 副词条索引
            
        Returns:
            int: 副词条等级
        """
        if not 0 <= index < self.sub_stat_count:
            raise ValueError(f"副词条索引必须在0到{self.sub_stat_count-1}之间")
        
        return self.sub_stats[index]
    
    def get_all_sub_stats(self):
        """
        获取所有副词条等级
        
        Returns:
            list: 副词条等级列表
        """
        return self.sub_stats.copy()
    
    def __str__(self):
        """返回装备的字符串表示"""
        sub_stats_str = ", ".join([f"副词条{i+1}:{level}级" for i, level in enumerate(self.sub_stats)])
        return f"装备(位置{self.position}, 等级{self.level}, {sub_stats_str})"
    
    def __repr__(self):
        """返回装备的详细字符串表示"""
        return f"Equipment(position={self.position}, level={self.level}, sub_stat_count={self.sub_stat_count}, sub_stats={self.sub_stats})"


# 使用示例
if __name__ == "__main__":
    # 创建一个位置为1，等级为50，有3个副词条的装备
    equipment = Equipment(position=1, level=50, sub_stat_count=3)
    print(f"创建的装备: {equipment}")
    
    # 设置副词条等级
    equipment.set_sub_stat_level(0, 3)  # 第一个副词条设为3级
    equipment.set_sub_stat_level(1, 5)  # 第二个副词条设为5级
    equipment.set_sub_stat_level(2, 2)  # 第三个副词条设为2级
    
    print(f"设置副词条后的装备: {equipment}")
    print(f"所有副词条等级: {equipment.get_all_sub_stats()}")
    print(f"第一个副词条等级: {equipment.get_sub_stat_level(0)}") 