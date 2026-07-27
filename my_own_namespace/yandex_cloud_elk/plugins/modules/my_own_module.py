#!/usr/bin/python
# -*- coding: utf-8 -*-

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import os

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Создает текстовый файл с заданным содержимым.
version_added: "1.0.0"
description: Модуль проверяет наличие файла. Если файла нет или его содержимое отличается, он перезаписывает его.
options:
    path:
        description: Абсолютный путь к файлу.
        required: true
        type: str
    content:
        description: Текстовое содержимое файла.
        required: true
        type: str
author:
    - Ваше Имя (@ваш_ник)
'''

EXAMPLES = r'''
- name: Создать файл с текстом
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/test_file.txt
    content: "Привет из кастомного модуля!"
'''

RETURN = r'''
path:
    description: Путь к созданному файлу.
    type: str
    returned: always
'''

from ansible.module_utils.basic import AnsibleModule

def run_module():
    # Описываем входные параметры
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        path=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']
    result['path'] = path

    # Проверяем текущее состояние файла
    file_exists = os.path.exists(path)
    current_content = ""

    if file_exists:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                current_content = f.read()
        except Exception as e:
            module.fail_json(msg=f"Не удалось прочитать файл: {str(e)}", **result)

    # Определяем, нужны ли изменения
    if not file_exists or current_content != content:
        result['changed'] = True

    # Если запущен check_mode, выходим без записи
    if module.check_mode:
        module.exit_json(**result)

    # Если изменения нужны, записываем файл
    if result['changed']:
        try:
            # Создаем директории, если их нет
            dir_name = os.path.dirname(path)
            if dir_name and not os.path.exists(dir_name):
                os.makedirs(dir_name)
                
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception as e:
            module.fail_json(msg=f"Ошибка при записи файла: {str(e)}", **result)

    module.exit_json(**result)

def main():
    run_module()

if __name__ == '__main__':
    main()
