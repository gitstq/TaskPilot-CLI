#!/usr/bin/env python3
"""
TaskPilot - Intelligent AI Task Decomposition & Execution Engine
智能AI任务分解与执行引擎

A lightweight CLI tool for intelligent task breakdown, execution planning,
and progress tracking with AI-powered suggestions.
"""

import os
import sys
import json
import re
import uuid
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict, field
from enum import Enum
import argparse


class TaskStatus(Enum):
    """任务状态枚举"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    CANCELLED = "cancelled"


class Priority(Enum):
    """优先级枚举"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class SubTask:
    """子任务数据结构"""
    id: str
    title: str
    description: str
    status: str = "pending"
    priority: str = "medium"
    estimated_hours: float = 1.0
    dependencies: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    completed_at: Optional[str] = None
    notes: str = ""


@dataclass
class Task:
    """主任务数据结构"""
    id: str
    title: str
    description: str
    status: str = "pending"
    priority: str = "medium"
    category: str = "general"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    deadline: Optional[str] = None
    subtasks: List[Dict] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    progress: float = 0.0
    total_estimated_hours: float = 0.0
    completed_hours: float = 0.0


class TaskPilot:
    """TaskPilot主类"""
    
    VERSION = "1.0.0"
    
    def __init__(self, data_dir: Optional[str] = None):
        """初始化TaskPilot"""
        self.data_dir = Path(data_dir) if data_dir else Path.home() / ".taskpilot"
        self.data_dir.mkdir(exist_ok=True)
        self.tasks_file = self.data_dir / "tasks.json"
        self.config_file = self.data_dir / "config.json"
        self.tasks: Dict[str, Task] = {}
        self.config = self._load_config()
        self._load_tasks()
    
    def _load_config(self) -> Dict:
        """加载配置文件"""
        if self.config_file.exists():
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "default_priority": "medium",
            "default_category": "general",
            "auto_save": True,
            "theme": "default"
        }
    
    def _save_config(self):
        """保存配置文件"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def _load_tasks(self):
        """加载任务数据"""
        if self.tasks_file.exists():
            with open(self.tasks_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for task_id, task_data in data.items():
                    self.tasks[task_id] = Task(**task_data)
    
    def _save_tasks(self):
        """保存任务数据"""
        data = {task_id: asdict(task) for task_id, task in self.tasks.items()}
        with open(self.tasks_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def _generate_id(self) -> str:
        """生成唯一ID"""
        return str(uuid.uuid4())[:8]
    
    def _calculate_progress(self, task: Task) -> float:
        """计算任务进度"""
        if not task.subtasks:
            return 100.0 if task.status == "completed" else 0.0
        
        completed = sum(1 for st in task.subtasks if st.get("status") == "completed")
        return round((completed / len(task.subtasks)) * 100, 1)
    
    def create_task(self, title: str, description: str = "", 
                    priority: str = "medium", category: str = "general",
                    deadline: Optional[str] = None, tags: Optional[List[str]] = None) -> str:
        """创建新任务"""
        task_id = self._generate_id()
        task = Task(
            id=task_id,
            title=title,
            description=description,
            priority=priority,
            category=category,
            deadline=deadline,
            tags=tags or []
        )
        self.tasks[task_id] = task
        if self.config.get("auto_save", True):
            self._save_tasks()
        return task_id
    
    def decompose_task(self, task_id: str, subtasks_data: List[Dict]) -> bool:
        """分解任务为子任务"""
        if task_id not in self.tasks:
            return False
        
        task = self.tasks[task_id]
        subtasks = []
        total_hours = 0
        
        for i, data in enumerate(subtasks_data, 1):
            subtask = SubTask(
                id=f"{task_id}-st{i}",
                title=data.get("title", f"子任务 {i}"),
                description=data.get("description", ""),
                priority=data.get("priority", "medium"),
                estimated_hours=data.get("estimated_hours", 1.0),
                dependencies=data.get("dependencies", [])
            )
            subtasks.append(asdict(subtask))
            total_hours += subtask.estimated_hours
        
        task.subtasks = subtasks
        task.total_estimated_hours = total_hours
        task.updated_at = datetime.now().isoformat()
        
        if self.config.get("auto_save", True):
            self._save_tasks()
        return True
    
    def update_subtask_status(self, task_id: str, subtask_id: str, 
                              status: str, notes: str = "") -> bool:
        """更新子任务状态"""
        if task_id not in self.tasks:
            return False
        
        task = self.tasks[task_id]
        for subtask in task.subtasks:
            if subtask.get("id") == subtask_id:
                subtask["status"] = status
                subtask["notes"] = notes
                if status == "completed":
                    subtask["completed_at"] = datetime.now().isoformat()
                    task.completed_hours += subtask.get("estimated_hours", 0)
                break
        
        task.progress = self._calculate_progress(task)
        task.updated_at = datetime.now().isoformat()
        
        # 检查是否所有子任务完成
        if task.progress == 100.0:
            task.status = "completed"
        elif task.progress > 0:
            task.status = "in_progress"
        
        if self.config.get("auto_save", True):
            self._save_tasks()
        return True
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """获取任务详情"""
        return self.tasks.get(task_id)
    
    def list_tasks(self, status: Optional[str] = None, 
                   category: Optional[str] = None,
                   priority: Optional[str] = None) -> List[Task]:
        """列出任务"""
        result = list(self.tasks.values())
        
        if status:
            result = [t for t in result if t.status == status]
        if category:
            result = [t for t in result if t.category == category]
        if priority:
            result = [t for t in result if t.priority == priority]
        
        return sorted(result, key=lambda x: x.created_at, reverse=True)
    
    def delete_task(self, task_id: str) -> bool:
        """删除任务"""
        if task_id in self.tasks:
            del self.tasks[task_id]
            if self.config.get("auto_save", True):
                self._save_tasks()
            return True
        return False
    
    def get_statistics(self) -> Dict:
        """获取任务统计信息"""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks.values() if t.status == "completed")
        in_progress = sum(1 for t in self.tasks.values() if t.status == "in_progress")
        pending = sum(1 for t in self.tasks.values() if t.status == "pending")
        
        categories = {}
        priorities = {}
        
        for task in self.tasks.values():
            categories[task.category] = categories.get(task.category, 0) + 1
            priorities[task.priority] = priorities.get(task.priority, 0) + 1
        
        total_hours = sum(t.total_estimated_hours for t in self.tasks.values())
        completed_hours = sum(t.completed_hours for t in self.tasks.values())
        
        return {
            "total_tasks": total,
            "completed": completed,
            "in_progress": in_progress,
            "pending": pending,
            "completion_rate": round((completed / total * 100), 1) if total > 0 else 0,
            "categories": categories,
            "priorities": priorities,
            "total_estimated_hours": round(total_hours, 1),
            "completed_hours": round(completed_hours, 1),
            "progress_rate": round((completed_hours / total_hours * 100), 1) if total_hours > 0 else 0
        }
    
    def smart_decompose(self, task_title: str, task_description: str) -> List[Dict]:
        """智能任务分解 - 基于任务描述自动生成子任务"""
        subtasks = []
        
        # 基于关键词的智能分解逻辑
        text = f"{task_title} {task_description}".lower()
        
        # 软件开发类任务模板
        if any(kw in text for kw in ["开发", "develop", "build", "create", "实现", "implement", "app", "application"]):
            subtasks = [
                {"title": "需求分析与设计", "description": "分析需求，设计系统架构和数据库模型", "estimated_hours": 4, "priority": "high"},
                {"title": "环境搭建", "description": "搭建开发环境，配置项目依赖", "estimated_hours": 2, "priority": "high"},
                {"title": "核心功能开发", "description": "实现核心业务逻辑和功能模块", "estimated_hours": 16, "priority": "high"},
                {"title": "单元测试", "description": "编写并运行单元测试，确保代码质量", "estimated_hours": 4, "priority": "medium"},
                {"title": "集成测试", "description": "进行系统集成测试，验证功能完整性", "estimated_hours": 3, "priority": "medium"},
                {"title": "文档编写", "description": "编写技术文档和使用说明", "estimated_hours": 3, "priority": "low"}
            ]
        # 写作/内容类任务
        elif any(kw in text for kw in ["写作", "write", "文章", "article", "文档", "documentation", "blog"]):
            subtasks = [
                {"title": "资料收集", "description": "收集相关资料和参考文献", "estimated_hours": 2, "priority": "high"},
                {"title": "大纲撰写", "description": "制定内容大纲和结构框架", "estimated_hours": 1.5, "priority": "high"},
                {"title": "初稿编写", "description": "完成内容初稿", "estimated_hours": 6, "priority": "high"},
                {"title": "内容审核", "description": "审核内容质量和准确性", "estimated_hours": 2, "priority": "medium"},
                {"title": "润色修改", "description": "优化语言表达和排版格式", "estimated_hours": 2, "priority": "medium"}
            ]
        # 研究/分析类任务
        elif any(kw in text for kw in ["研究", "research", "分析", "analysis", "调研", "investigate"]):
            subtasks = [
                {"title": "文献调研", "description": "查阅相关文献和资料", "estimated_hours": 4, "priority": "high"},
                {"title": "数据收集", "description": "收集所需数据和信息", "estimated_hours": 3, "priority": "high"},
                {"title": "数据分析", "description": "对收集的数据进行分析和处理", "estimated_hours": 5, "priority": "high"},
                {"title": "结论总结", "description": "总结研究发现和结论", "estimated_hours": 2, "priority": "medium"},
                {"title": "报告撰写", "description": "撰写研究报告", "estimated_hours": 4, "priority": "medium"}
            ]
        # 设计类任务
        elif any(kw in text for kw in ["设计", "design", "ui", "ux", "界面", "prototype"]):
            subtasks = [
                {"title": "需求理解", "description": "理解设计需求和目标用户", "estimated_hours": 2, "priority": "high"},
                {"title": "竞品分析", "description": "分析竞品设计方案", "estimated_hours": 2, "priority": "medium"},
                {"title": "草图绘制", "description": "绘制设计草图和线框图", "estimated_hours": 3, "priority": "high"},
                {"title": "视觉设计", "description": "完成视觉设计和细节优化", "estimated_hours": 6, "priority": "high"},
                {"title": "设计评审", "description": "进行设计评审和修改", "estimated_hours": 2, "priority": "medium"}
            ]
        # 默认通用模板
        else:
            subtasks = [
                {"title": "任务规划", "description": "明确任务目标和执行计划", "estimated_hours": 1, "priority": "high"},
                {"title": "资料准备", "description": "收集必要的资料和资源", "estimated_hours": 2, "priority": "medium"},
                {"title": "执行实施", "description": "执行主要任务内容", "estimated_hours": 8, "priority": "high"},
                {"title": "质量检查", "description": "检查任务完成质量", "estimated_hours": 1.5, "priority": "medium"},
                {"title": "总结归档", "description": "总结任务成果并归档", "estimated_hours": 1, "priority": "low"}
            ]
        
        return subtasks


class TaskPilotCLI:
    """TaskPilot命令行界面"""
    
    def __init__(self):
        self.pilot = TaskPilot()
    
    def run(self):
        """运行CLI"""
        parser = argparse.ArgumentParser(
            description="TaskPilot - Intelligent AI Task Decomposition & Execution Engine",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s create "开发新功能" -d "实现用户认证模块" -p high
  %(prog)s list --status pending
  %(prog)s decompose <task_id> --smart
  %(prog)s stats
            """
        )
        
        subparsers = parser.add_subparsers(dest="command", help="Available commands")
        
        # create command
        create_parser = subparsers.add_parser("create", help="Create a new task")
        create_parser.add_argument("title", help="Task title")
        create_parser.add_argument("-d", "--description", default="", help="Task description")
        create_parser.add_argument("-p", "--priority", choices=["low", "medium", "high", "critical"],
                                   default="medium", help="Task priority")
        create_parser.add_argument("-c", "--category", default="general", help="Task category")
        create_parser.add_argument("--deadline", help="Task deadline (YYYY-MM-DD)")
        create_parser.add_argument("-t", "--tags", nargs="+", help="Task tags")
        create_parser.add_argument("--smart", action="store_true", help="Auto-decompose task")
        
        # list command
        list_parser = subparsers.add_parser("list", help="List tasks")
        list_parser.add_argument("--status", choices=["pending", "in_progress", "completed", "blocked", "cancelled"],
                                help="Filter by status")
        list_parser.add_argument("--category", help="Filter by category")
        list_parser.add_argument("--priority", choices=["low", "medium", "high", "critical"],
                                help="Filter by priority")
        
        # show command
        show_parser = subparsers.add_parser("show", help="Show task details")
        show_parser.add_argument("task_id", help="Task ID")
        
        # decompose command
        decomp_parser = subparsers.add_parser("decompose", help="Decompose task into subtasks")
        decomp_parser.add_argument("task_id", help="Task ID")
        decomp_parser.add_argument("--smart", action="store_true", help="Use smart decomposition")
        
        # update command
        update_parser = subparsers.add_parser("update", help="Update subtask status")
        update_parser.add_argument("task_id", help="Task ID")
        update_parser.add_argument("subtask_id", help="Subtask ID")
        update_parser.add_argument("status", choices=["pending", "in_progress", "completed", "blocked"],
                                  help="New status")
        update_parser.add_argument("-n", "--notes", default="", help="Status notes")
        
        # delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("task_id", help="Task ID")
        delete_parser.add_argument("-y", "--yes", action="store_true", help="Confirm deletion")
        
        # stats command
        stats_parser = subparsers.add_parser("stats", help="Show statistics")
        
        # config command
        config_parser = subparsers.add_parser("config", help="Manage configuration")
        config_parser.add_argument("--set", nargs=2, metavar=("KEY", "VALUE"), action="append",
                                  help="Set configuration value")
        config_parser.add_argument("--get", metavar="KEY", help="Get configuration value")
        
        # version command
        version_parser = subparsers.add_parser("version", help="Show version")
        
        args = parser.parse_args()
        
        if not args.command:
            parser.print_help()
            return
        
        try:
            getattr(self, f"cmd_{args.command}")(args)
        except Exception as e:
            print(f"❌ Error: {e}", file=sys.stderr)
            sys.exit(1)
    
    def cmd_create(self, args):
        """创建任务命令"""
        task_id = self.pilot.create_task(
            title=args.title,
            description=args.description,
            priority=args.priority,
            category=args.category,
            deadline=args.deadline,
            tags=args.tags
        )
        
        print(f"✅ Task created successfully!")
        print(f"   ID: {task_id}")
        print(f"   Title: {args.title}")
        
        if args.smart:
            subtasks = self.pilot.smart_decompose(args.title, args.description)
            self.pilot.decompose_task(task_id, subtasks)
            print(f"   Auto-decomposed into {len(subtasks)} subtasks")
    
    def cmd_list(self, args):
        """列出任务命令"""
        tasks = self.pilot.list_tasks(
            status=args.status,
            category=args.category,
            priority=args.priority
        )
        
        if not tasks:
            print("📭 No tasks found")
            return
        
        print(f"\n📋 Tasks ({len(tasks)} total)\n")
        print(f"{'ID':<10} {'Status':<12} {'Priority':<10} {'Progress':<10} {'Title':<30}")
        print("-" * 80)
        
        status_icons = {
            "pending": "⏳",
            "in_progress": "🔄",
            "completed": "✅",
            "blocked": "🚫",
            "cancelled": "❌"
        }
        
        priority_colors = {
            "low": "\033[90m",
            "medium": "\033[0m",
            "high": "\033[93m",
            "critical": "\033[91m"
        }
        
        reset = "\033[0m"
        
        for task in tasks:
            status_icon = status_icons.get(task.status, "❓")
            progress_bar = self._progress_bar(task.progress, 8)
            title = task.title[:28] + ".." if len(task.title) > 30 else task.title
            
            print(f"{task.id:<10} {status_icon} {task.status:<10} {task.priority:<10} {progress_bar:<10} {title}")
        
        print()
    
    def _progress_bar(self, progress: float, width: int = 20) -> str:
        """生成进度条"""
        filled = int(width * progress / 100)
        bar = "█" * filled + "░" * (width - filled)
        return f"{bar} {progress:.0f}%"
    
    def cmd_show(self, args):
        """显示任务详情命令"""
        task = self.pilot.get_task(args.task_id)
        if not task:
            print(f"❌ Task not found: {args.task_id}")
            return
        
        status_icons = {
            "pending": "⏳",
            "in_progress": "🔄",
            "completed": "✅",
            "blocked": "🚫",
            "cancelled": "❌"
        }
        
        print(f"\n📋 Task Details\n")
        print(f"{'='*60}")
        print(f"{status_icons.get(task.status, '❓')} {task.title}")
        print(f"{'='*60}")
        print(f"ID: {task.id}")
        print(f"Status: {task.status}")
        print(f"Priority: {task.priority}")
        print(f"Category: {task.category}")
        print(f"Progress: {self._progress_bar(task.progress)}")
        print(f"Created: {task.created_at}")
        print(f"Updated: {task.updated_at}")
        if task.deadline:
            print(f"Deadline: {task.deadline}")
        if task.tags:
            print(f"Tags: {', '.join(task.tags)}")
        
        if task.description:
            print(f"\nDescription:")
            print(f"  {task.description}")
        
        if task.subtasks:
            print(f"\n📁 Subtasks ({len(task.subtasks)} total):")
            print(f"{'ID':<15} {'Status':<12} {'Hours':<8} {'Title':<30}")
            print("-" * 70)
            for st in task.subtasks:
                status_icon = status_icons.get(st.get("status", "pending"), "⏳")
                st_id = st.get("id", "")[:12]
                st_title = st.get("title", "")[:28]
                hours = st.get("estimated_hours", 0)
                print(f"{st_id:<15} {status_icon} {st.get('status', 'pending'):<10} {hours:<8} {st_title}")
        
        print()
    
    def cmd_decompose(self, args):
        """分解任务命令"""
        task = self.pilot.get_task(args.task_id)
        if not task:
            print(f"❌ Task not found: {args.task_id}")
            return
        
        if args.smart:
            subtasks = self.pilot.smart_decompose(task.title, task.description)
            self.pilot.decompose_task(args.task_id, subtasks)
            print(f"✅ Task '{task.title}' smart-decomposed into {len(subtasks)} subtasks:")
            for i, st in enumerate(subtasks, 1):
                print(f"   {i}. {st['title']} ({st['estimated_hours']}h, {st['priority']})")
        else:
            print("ℹ️ Use --smart flag for automatic decomposition")
    
    def cmd_update(self, args):
        """更新子任务状态命令"""
        success = self.pilot.update_subtask_status(
            args.task_id,
            args.subtask_id,
            args.status,
            args.notes
        )
        
        if success:
            print(f"✅ Subtask {args.subtask_id} updated to '{args.status}'")
            task = self.pilot.get_task(args.task_id)
            print(f"   Task progress: {task.progress}%")
        else:
            print(f"❌ Failed to update subtask")
    
    def cmd_delete(self, args):
        """删除任务命令"""
        task = self.pilot.get_task(args.task_id)
        if not task:
            print(f"❌ Task not found: {args.task_id}")
            return
        
        if not args.yes:
            confirm = input(f"⚠️ Delete task '{task.title}'? [y/N]: ")
            if confirm.lower() != 'y':
                print("Cancelled")
                return
        
        if self.pilot.delete_task(args.task_id):
            print(f"✅ Task '{task.title}' deleted")
        else:
            print(f"❌ Failed to delete task")
    
    def cmd_stats(self, args):
        """显示统计信息命令"""
        stats = self.pilot.get_statistics()
        
        print(f"\n📊 Task Statistics\n")
        print(f"{'='*50}")
        print(f"Total Tasks: {stats['total_tasks']}")
        print(f"Completed: {stats['completed']} ✅")
        print(f"In Progress: {stats['in_progress']} 🔄")
        print(f"Pending: {stats['pending']} ⏳")
        print(f"Completion Rate: {stats['completion_rate']}%")
        print(f"\nEstimated Hours: {stats['total_estimated_hours']}h")
        print(f"Completed Hours: {stats['completed_hours']}h")
        print(f"Progress Rate: {stats['progress_rate']}%")
        
        if stats['categories']:
            print(f"\n📁 Categories:")
            for cat, count in sorted(stats['categories'].items(), key=lambda x: -x[1]):
                print(f"   {cat}: {count}")
        
        if stats['priorities']:
            print(f"\n🔥 Priorities:")
            for pri, count in sorted(stats['priorities'].items(), key=lambda x: -x[1]):
                print(f"   {pri}: {count}")
        
        print()
    
    def cmd_config(self, args):
        """配置管理命令"""
        if args.get:
            value = self.pilot.config.get(args.get)
            print(f"{args.get}: {value}")
        elif args.set:
            for key, value in args.set:
                self.pilot.config[key] = value
            self.pilot._save_config()
            print(f"✅ Configuration updated")
        else:
            print("Current Configuration:")
            for key, value in self.pilot.config.items():
                print(f"  {key}: {value}")
    
    def cmd_version(self, args):
        """显示版本命令"""
        print(f"TaskPilot v{TaskPilot.VERSION}")


def main():
    """主入口函数"""
    cli = TaskPilotCLI()
    cli.run()


if __name__ == "__main__":
    main()
