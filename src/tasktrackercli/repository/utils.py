import json


def create_formatted_tasks(tasks: list[dict]) -> str | None:
    try:
        if len(tasks) != 0:
            formatted_list_task = json.dumps(tasks, indent=4, ensure_ascii=False)
            return formatted_list_task
    except Exception as err:
        print(f'{err} - Error in creating formatted tasks!')
        return None
    else:
        empty_tasks = json.dumps([{}], indent=4, ensure_ascii=False)
        return empty_tasks
