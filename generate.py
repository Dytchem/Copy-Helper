import os
import sys
import re
import shutil


def replace_placeholders(s, d, idx):
    """高效替换字符串中的占位符 [key] 为 d[key][idx]"""
    for key in d:
        if idx < len(d[key]):
            s = s.replace(f"[{key}]", str(d[key][idx]))
    return s


def main():
    if len(sys.argv) != 4:
        print("Usage: python generate.py path0 path1 path_py")
        print("  path0: Source directory with [placeholder] (e.g., [name])")
        print("  path1: Target directory")
        print("  path_py: Python file with 'dic()' returning dict")
        sys.exit(1)

    path0, path1, path_py = sys.argv[1], sys.argv[2], sys.argv[3]

    # 加载字典
    try:
        with open(path_py, "r") as f:
            code = f.read()
        local_vars = {}
        exec(code, local_vars)
        d = local_vars["dic"]()
    except Exception as e:
        print(f"Error loading dictionary: {e}")
        sys.exit(1)

    # 验证字典长度
    if not d:
        print("Error: Dictionary is empty.")
        sys.exit(1)

    L = len(next(iter(d.values())))
    for key, values in d.items():
        if len(values) != L:
            print(f"Error: Inconsistent list lengths for key '{key}'.")
            sys.exit(1)

    # 创建目标目录
    os.makedirs(path1, exist_ok=True)

    # 处理源文件夹
    if os.path.isdir(path0):
        base_name = os.path.basename(path0)
        src_files = []

        # 预收集所有文件路径
        for root, _, files in os.walk(path0):
            for file in files:
                src_files.append((os.path.relpath(root, path0), file))

        # 生成目标文件夹并复制内容
        for idx in range(L):
            # 生成目标文件夹名
            new_base = replace_placeholders(base_name, d, idx)
            target_dir = os.path.join(path1, new_base)
            os.makedirs(target_dir, exist_ok=True)

            # 复制文件
            for rel_path, file_name in src_files:
                # 生成新文件路径
                new_rel_path = replace_placeholders(rel_path, d, idx)
                new_file_name = replace_placeholders(file_name, d, idx)

                src_path = os.path.join(path0, rel_path, file_name)
                dest_path = os.path.join(target_dir, new_rel_path, new_file_name)
                os.makedirs(os.path.dirname(dest_path), exist_ok=True)

                # 替换内容并写入
                with open(src_path, "r") as f:
                    content = f.read()
                new_content = replace_placeholders(content, d, idx)

                with open(dest_path, "w") as f:
                    f.write(new_content)

        print(f"✅ Generated {L} directories in {path1}")

    # 处理单个文件
    elif os.path.isfile(path0):
        base_name = os.path.basename(path0)
        for idx in range(L):
            new_base = replace_placeholders(base_name, d, idx)
            dest_path = os.path.join(path1, new_base)

            with open(path0, "r") as f:
                content = f.read()
            new_content = replace_placeholders(content, d, idx)

            with open(dest_path, "w") as f:
                f.write(new_content)

        print(f"✅ Generated {L} files in {path1}")

    else:
        print(f"Error: {path0} is not a valid directory or file.")
        sys.exit(1)


if __name__ == "__main__":
    main()
