# -*- coding: utf-8 -*-
"""
ICCID 卡片信息解析工具
======================

解析中国移动物联网卡（ICCID）编码，自动提取运营商、省份、生产年份、
制卡商、序列号等信息。

ICCID（Integrated Circuit Card Identifier，集成电路卡识别码）是 SIM 卡的
全球唯一识别码，共 20 位数字。中国移动物联网卡采用 ITU-T E.118 定义的编码结构：

    [0:2]   89        行业标识（电信）
    [2:4]   86        国家代码（中国）
    [4:6]   XX        运营商代码
    [6:8]   XX        业务接入号
    [8:10]  XX        省份代码
    [10:12] XX        生产年份
    [12]    X         制卡商编号
    [13:]   XXXXXXX   序列号

用法：
    python iccid_parser.py
    按提示输入 20 位 ICCID 即可。
"""

from __future__ import annotations

# 省份代码 -> 省份名称（ICCID 第 9-10 位）
PROVINCE_CODES = {
    '01': '北京', '02': '天津', '03': '河北', '04': '山西', '05': '内蒙古',
    '06': '辽宁', '07': '吉林', '08': '黑龙江', '09': '上海', '10': '江苏',
    '11': '浙江', '12': '安徽', '13': '福建', '14': '江西', '15': '山东',
    '16': '河南', '17': '湖北', '18': '湖南', '19': '广东', '20': '广西',
    '21': '海南', '22': '四川', '23': '贵州', '24': '云南', '25': '西藏',
    '26': '陕西', '27': '甘肃', '28': '青海', '29': '宁夏', '30': '新疆',
    '31': '重庆', '32': '台湾', '33': '香港', '34': '澳门', '35': '国际',
    '36': '集成电路创新中心', '99': '通用',
}

# 生产年份代码 -> 年份（ICCID 第 11-12 位）
PRODUCTION_YEARS = {f'{year:02d}': str(2000 + year) for year in range(100)}

# 制卡商编号 -> 制卡商名称（ICCID 第 13 位）
CARD_MANUFACTURERS = {
    '0': '雅斯拓', '1': 'GEMPLUS', '2': '武汉天喻', '3': '江西捷德',
    '4': '珠海东信和平', '5': '大唐微电子通', '6': '航天九州通', '7': '北京握奇',
    '8': '恒宝', '9': '北京华虹', 'A': '上海柯斯', 'B': '欧贝特',
    'C': '楚天龙', 'F': 'SoftSIM卡商',
}

# 运营商代码 -> 运营商名称（ICCID 第 5-6 位）
# 注：00/01/03 为三大运营商主代码，其余为物联网子网代码，请以官方编码规范为准。
OPERATORS = {
    '00': '中国移动',
    '01': '中国联通',
    '03': '中国电信',
    '02': '中国移动物联网',
    '04': '中国移动物联网',
    '06': '中国移动物联网',
    '07': '中国移动物联网',
    '08': '中国移动物联网',
    '09': '中国联通物联网',
    '11': '中国电信物联网',
    '13': '中国电信物联网',
}


def parse_iccid(iccid: str) -> dict:
    """解析 20 位 ICCID，返回卡片信息字典。

    参数:
        iccid: 20 位数字字符串。

    返回:
        包含国家、运营商、省份、生产年份、制卡商、序列号等字段的字典。
        输入非法时返回 {'错误': '...'}。
    """
    iccid = iccid.strip()

    if len(iccid) != 20 or not iccid.isdigit():
        return {'错误': '无效的 ICCID：应为 20 位数字'}

    operator_code = iccid[4:6]
    province_code = iccid[8:10]

    return {
        '国家': '中国',
        '运营商代码': operator_code,
        '运营商': OPERATORS.get(operator_code, '未知'),
        '业务接入号': iccid[6:8],
        '省份代码': province_code,
        '省份': PROVINCE_CODES.get(province_code, '未知'),
        '生产年份': PRODUCTION_YEARS.get(iccid[10:12], '未知'),
        '制卡商': CARD_MANUFACTURERS.get(iccid[12], '未知'),
        '序列号': iccid[13:],
    }


def _print_result(info: dict) -> None:
    """以对齐格式打印解析结果。"""
    if '错误' in info:
        print(f'\n[错误] {info["错误"]}\n')
        return

    labels = ['国家', '运营商', '运营商代码', '业务接入号',
              '省份', '省份代码', '生产年份', '制卡商', '序列号']
    print()
    for label in labels:
        print(f'  {label}：{info[label]}')
    print()


def main() -> None:
    """命令行入口：循环读取 ICCID 并解析。"""
    print('=' * 40)
    print('  ICCID 卡片信息解析工具')
    print('  适用：中国移动物联网卡')
    print('=' * 40)
    while True:
        raw = input('\n请输入 20 位 ICCID（输入 q 退出）：').strip()
        if raw.lower() in ('q', 'quit', 'exit'):
            print('已退出。')
            break
        _print_result(parse_iccid(raw))


if __name__ == '__main__':
    main()
