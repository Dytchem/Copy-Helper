# generate.py - 批量格式化复制文件/文件夹

批量处理文件夹或文件，根据字典中的列表值替换占位符并生成多个副本。

## 功能特点

- ✅ **智能占位符替换**：自动替换文件名和内容中的 `[key]` 占位符
- ✅ **保留目录结构**：复制时保留原始文件夹结构
- ✅ **严格长度验证**：确保所有列表长度一致
- ✅ **高效处理**：预收集文件路径，避免重复遍历
- ✅ **简洁输出**：只显示关键结果，无冗余调试信息

## 快速开始

### 1. 创建字典配置文件 (`config.py`)

```python
def dic():
    return {
        'name': ['0', '1', '2'],
        'color': ['red', 'blue', 'green']
    }
```

### 2. 准备源文件结构

```
[name]/report_[color].txt
[name]/subfolder/data_[name].txt
```

### 3. 运行程序

```bash
python generate.py [name] target config.py
```

### 4. 生成结果

```
target/0/report_red.txt
target/0/subfolder/data_0.txt
target/1/report_blue.txt
target/1/subfolder/data_1.txt
target/2/report_green.txt
target/2/subfolder/data_2.txt
```

## 使用说明

### 命令格式

```bash
python generate.py <path0> <path1> <path_py>
```

| 参数 | 说明 |
|------|------|
| `path0` | 源文件夹或文件（可包含占位符，如 `[name]`） |
| `path1` | 目标目录（将生成的文件夹/文件存放于此） |
| `path_py` | Python文件，包含 `dic()` 函数返回字典 |

### 字典要求

- 所有列表长度必须一致（如 `name` 和 `color` 都必须是3个元素）
- 占位符格式：`[key]`（字母/数字，无空格）
- 未找到的key会被原样保留

## 示例

### 1. 文件夹占位符示例

```bash
# 源目录结构
source/[name]/file_[color].txt

# 运行命令
python generate.py source target config.py

# 生成结果
target/0/file_red.txt
target/1/file_blue.txt
target/2/file_green.txt
```

### 2. 单文件占位符示例

```bash
# 源文件
report_[name]_v[version].txt

# 运行命令
python generate.py report_[name]_v[version].txt output config.py

# 生成结果
output/report_0_v1.txt
output/report_1_v2.txt
output/report_2_v3.txt
```

## 错误处理

| 错误类型 | 输出信息 | 解决方案 |
|----------|----------|----------|
| 字典为空 | `Error: Dictionary is empty.` | 确保 `dic()` 返回非空字典 |
| 列表长度不一致 | `Error: Inconsistent list lengths for key 'color'.` | 确保所有列表长度相同 |
| 源路径不存在 | `Error: [path] is not a valid directory or file.` | 检查 `path0` 路径是否存在 |
| 缺少 dic() 函数 | `Error loading dictionary: ...` | 确保 `path_py` 包含 `dic()` 函数 |

## 为什么选择这个工具？

1. **简单高效**：无需复杂配置，一行命令完成批量生成
2. **安全可靠**：自动验证字典结构，避免生成错误文件
3. **保留原结构**：完美保留原始文件夹和文件层次
4. **零依赖**：纯Python标准库实现，无需额外安装

> 💡 **提示**：确保 `config.py` 中的 `dic()` 返回的字典所有列表长度一致（如 `name` 和 `color` 都必须是3个元素）。程序会自动验证并报错。

---

Copyright (c) 2025 Qwen Assistant
