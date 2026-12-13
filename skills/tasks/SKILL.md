---
name: tasks
description: Use this skill when the user asks to create, modify, update, view, delete, pause, or resume scheduled tasks or reminders. Also use when the user asks about task results, wants to check what tasks are running, or asks 'what tasks do I have?'. Triggers on 'create a reminder', 'schedule a task', 'remind me every', 'check my tasks', 'update task', 'edit task', 'change task', 'delete task', 'pause task', 'task results', 'what did my task find', or any request involving recurring automated Grok actions.
---

# Task Management

Use connected tools: task_create, task_list, task_update, task_pause, task_delete, task_get_results via call_connected_tool / search_connected_tools.

Cadence uses RRULE (e.g. RRULE:FREQ=DAILY, RRULE:FREQ=WEEKLY;BYDAY=MO).
Default time 09:00, user's timezone.
