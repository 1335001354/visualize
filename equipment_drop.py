import random
import pandas as pd
from equipment import Equipment

class EquipmentDrop:
    """
    装备掉落类
    包含副词条概率分布，根据装备等级区间确定副词条等级概率
    从Excel文件动态读取概率分布数据
    """
    
    # 装备等级区间（固定不变）
    LEVEL_RANGES = ["0-30", "30-100", "100-200", "200-250", "250-300", "300-350", ">350"]
    
    # 副词条类型名称（可以根据需要修改）
    SUB_STAT_NAMES = [
        "攻击力", "防御力", "生命值", "暴击率", "暴击伤害",
        "元素精通", "元素充能效率", "治疗加成", "护盾强效", "冷却缩减", "移动速度"
    ]
    
    # 类变量存储从Excel读取的概率分布数据
    SUB_STAT_WEIGHT_DISTRIBUTION = {}
    
    @classmethod
    def load_probability_data_from_excel(cls, file_path, start_row=3, start_col=4, num_sub_stats=None):
        """
        从Excel文件加载副词条概率分布数据
        
        Args:
            file_path (str): Excel文件路径
            start_row (int): 起始行号（从0开始，E4对应行号3）
            start_col (int): 起始列号（从0开始，E列对应列号4）
            num_sub_stats (int): 副词条数量，如果为None则自动检测
        """
        try:
            # 读取Excel文件
            df = pd.read_excel(file_path, header=None)
            
            # 确定副词条数量
            if num_sub_stats is None:
                # 自动检测：从起始行开始向下查找，直到遇到空行或数据结束
                num_sub_stats = 0
                for i in range(start_row, len(df)):
                    if pd.isna(df.iloc[i, start_col]) or str(df.iloc[i, start_col]).strip() == '':
                        break
                    num_sub_stats += 1
            
            # 清空现有数据
            cls.SUB_STAT_WEIGHT_DISTRIBUTION = {}
            
            # 读取每个等级区间的数据
            for col_idx, level_range in enumerate(cls.LEVEL_RANGES):
                col = start_col + col_idx
                if col >= len(df.columns):
                    break
                
                level_data = []
                for row_idx in range(start_row, start_row + num_sub_stats):
                    if row_idx >= len(df):
                        break
                    
                    cell_value = df.iloc[row_idx, col]
                    if pd.isna(cell_value):
                        # 如果单元格为空，使用默认权重
                        weights = [100, 0, 0, 0, 0]
                    else:
                        # 解析格式为 "100|50|25|0|0" 的数据
                        try:
                            weights_str = str(cell_value).strip()
                            weights = [int(w.strip()) for w in weights_str.split('|')]
                            # 确保有5个等级
                            while len(weights) < 5:
                                weights.append(0)
                            weights = weights[:5]  # 只取前5个
                        except (ValueError, AttributeError):
                            # 解析失败时使用默认权重
                            weights = [100, 0, 0, 0, 0]
                    
                    level_data.append(weights)
                
                cls.SUB_STAT_WEIGHT_DISTRIBUTION[level_range] = level_data
            
            print(f"成功加载概率分布数据：{len(cls.SUB_STAT_WEIGHT_DISTRIBUTION)}个等级区间，{num_sub_stats}种副词条")
            
        except Exception as e:
            print(f"加载Excel文件时出错: {e}")
            # 加载失败时使用默认数据
            cls._load_default_data()
    
    @classmethod
    def _load_default_data(cls):
        """
        加载默认的概率分布数据（作为备用）
        """
        cls.SUB_STAT_WEIGHT_DISTRIBUTION = {
            "0-30": [[100, 0, 0, 0, 0]] * 11,
            "30-100": [[100, 50, 0, 0, 0]] * 11,
            "100-200": [[100, 50, 25, 0, 0]] * 11,
            "200-250": [[100, 75, 50, 25, 0]] * 11,
            "250-300": [[100, 100, 50, 50, 25]] * 11,
            "300-350": [[100, 100, 100, 50, 50]] * 11,
            ">350": [[100, 100, 100, 75, 75]] * 11
        }
        print("使用默认概率分布数据")
    
    @classmethod
    def get_level_range(cls, level):
        """
        根据装备等级获取对应的等级区间
        
        Args:
            level (int): 装备等级
            
        Returns:
            str: 等级区间字符串
        """
        if 0 <= level <= 30:
            return "0-30"
        elif 31 <= level <= 100:
            return "30-100"
        elif 101 <= level <= 200:
            return "100-200"
        elif 201 <= level <= 250:
            return "200-250"
        elif 251 <= level <= 300:
            return "250-300"
        elif 301 <= level <= 350:
            return "300-350"
        else:
            return ">350"
    
    @classmethod
    def calculate_probabilities(cls, weights):
        """
        根据权重计算概率
        
        Args:
            weights (list): 权重列表
            
        Returns:
            list: 概率列表
        """
        total_weight = sum(weights)
        if total_weight == 0:
            return [0] * len(weights)
        
        return [weight / total_weight for weight in weights]
    
    @classmethod
    def generate_sub_stat_type_and_level(cls, equipment_level, used_types=None):
        """
        根据装备等级生成副词条类型和等级
        
        Args:
            equipment_level (int): 装备等级
            used_types (set): 已使用的副词条类型集合
            
        Returns:
            tuple: (副词条类型索引, 副词条等级)
        """
        if used_types is None:
            used_types = set()
        
        # 检查是否已加载数据
        if not cls.SUB_STAT_WEIGHT_DISTRIBUTION:
            raise ValueError("请先调用 load_probability_data_from_excel() 加载概率分布数据")
        
        level_range = cls.get_level_range(equipment_level)
        if level_range not in cls.SUB_STAT_WEIGHT_DISTRIBUTION:
            raise ValueError(f"未找到等级区间 {level_range} 的概率分布数据")
        
        weight_distribution = cls.SUB_STAT_WEIGHT_DISTRIBUTION[level_range]
        
        # 过滤掉已使用的副词条类型
        available_types = []
        for i, weights in enumerate(weight_distribution):
            if i not in used_types:
                available_types.append((i, weights))
        
        if not available_types:
            raise ValueError("没有可用的副词条类型")
        
        # 计算所有可用类型的权重总和（排除已使用的类型）
        total_weight = sum(weights[0] for _, weights in available_types)
        
        # 基于权重选择副词条类型
        rand = random.random() * total_weight
        cumulative_weight = 0
        
        for type_index, weights in available_types:
            cumulative_weight += weights[0]
            if rand <= cumulative_weight:
                # 根据权重生成副词条等级
                probabilities = cls.calculate_probabilities(weights)
                rand_level = random.random()
                cumulative_prob = 0
                
                for level, prob in enumerate(probabilities, 1):
                    cumulative_prob += prob
                    if rand_level <= cumulative_prob:
                        return type_index, level
                
                # 默认返回1级
                return type_index, 1
        
        # 理论上不会到达这里，但为了安全起见
        return available_types[0][0], 1
    
    @classmethod
    def generate_equipment(cls, position, level, sub_stat_count):
        """
        生成一个装备，包含随机生成的副词条类型和等级
        
        Args:
            position (int): 位置编号 (1-6)
            level (int): 装备等级 (0-1000)
            sub_stat_count (int): 副词条数量 (1-4)
            
        Returns:
            Equipment: 生成的装备对象
        """
        # 创建装备
        equipment = Equipment(position, level, sub_stat_count)
        
        # 记录已使用的副词条类型
        used_types = set()
        
        # 为每个副词条生成类型和等级
        for i in range(sub_stat_count):
            type_index, sub_stat_level = cls.generate_sub_stat_type_and_level(level, used_types)
            used_types.add(type_index)
            equipment.set_sub_stat_level(i, sub_stat_level)
        
        return equipment
    
    @classmethod
    def get_probability_info(cls, level):
        """
        获取指定等级的概率分布信息
        
        Args:
            level (int): 装备等级
            
        Returns:
            dict: 包含等级区间和概率分布的信息
        """
        if not cls.SUB_STAT_WEIGHT_DISTRIBUTION:
            raise ValueError("请先调用 load_probability_data_from_excel() 加载概率分布数据")
        
        level_range = cls.get_level_range(level)
        if level_range not in cls.SUB_STAT_WEIGHT_DISTRIBUTION:
            raise ValueError(f"未找到等级区间 {level_range} 的概率分布数据")
        
        weight_distribution = cls.SUB_STAT_WEIGHT_DISTRIBUTION[level_range]
        
        result = {
            "level_range": level_range,
            "sub_stats": {}
        }
        
        for i, weights in enumerate(weight_distribution):
            if i < len(cls.SUB_STAT_NAMES):
                stat_name = cls.SUB_STAT_NAMES[i]
            else:
                stat_name = f"副词条{i+1}"
            
            probabilities = cls.calculate_probabilities(weights)
            result["sub_stats"][stat_name] = {
                f"{j+1}级": f"{prob * 100:.1f}%" 
                for j, prob in enumerate(probabilities)
            }
        
        return result
    
    @classmethod
    def get_loaded_data_info(cls):
        """
        获取已加载数据的信息
        
        Returns:
            dict: 数据信息
        """
        if not cls.SUB_STAT_WEIGHT_DISTRIBUTION:
            return {"status": "未加载数据"}
        
        info = {
            "status": "已加载数据",
            "level_ranges": list(cls.SUB_STAT_WEIGHT_DISTRIBUTION.keys()),
            "sub_stat_count": len(next(iter(cls.SUB_STAT_WEIGHT_DISTRIBUTION.values()))) if cls.SUB_STAT_WEIGHT_DISTRIBUTION else 0
        }
        return info


# 使用示例
if __name__ == "__main__":
    # 首先加载Excel数据
    try:
        EquipmentDrop.load_probability_data_from_excel(
            file_path='prosthesisSecondaryAttribute.xlsx',
            start_row=3,  # E4对应行号3
            start_col=4,  # E列对应列号4
            num_sub_stats=11  # 11种副词条
        )
    except Exception as e:
        print(f"加载Excel文件失败: {e}")
        print("使用默认数据")
        EquipmentDrop._load_default_data()
    
    # 显示加载的数据信息
    info = EquipmentDrop.get_loaded_data_info()
    print(f"数据状态: {info}")
    
    # 测试不同等级的装备生成
    test_levels = [15, 50, 150, 225, 275, 325, 400]
    
    for level in test_levels:
        print(f"\n=== 装备等级 {level} ===")
        
        # 获取概率信息
        prob_info = EquipmentDrop.get_probability_info(level)
        print(f"等级区间: {prob_info['level_range']}")
        print("副词条概率分布示例（前3种）:")
        for i, (name, probs) in enumerate(prob_info['sub_stats'].items()):
            if i >= 3:  # 只显示前3种
                break
            print(f"  {name}:")
            for level_name, prob in probs.items():
                print(f"    {level_name}: {prob}")
        
        # 生成装备
        equipment = EquipmentDrop.generate_equipment(position=1, level=level, sub_stat_count=3)
        print(f"生成的装备: {equipment}")
        
        # 多次生成查看概率分布
        print("多次生成示例:")
        for i in range(5):
            test_equipment = EquipmentDrop.generate_equipment(position=1, level=level, sub_stat_count=1)
            print(f"  第{i+1}次: 副词条等级 {test_equipment.get_sub_stat_level(0)}") 