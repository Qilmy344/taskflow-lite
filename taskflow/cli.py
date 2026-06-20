import click
from taskflow.store import TaskStore
from taskflow.display import render_table, render_stats

@click.group()
@click.pass_context
def cli(ctx):
    """TaskFlow Lite - CLI Task Manager"""
    ctx.ensure_object(dict)
    ctx.obj["store"] = TaskStore()

@cli.command()
@click.argument("title")
@click.option("-p", "--priority", type=click.Choice(["1","2","3","4"]), default="3")
@click.option("-d", "--due", default=None, help="Due date (YYYY-MM-DD)")
@click.pass_context
def add(ctx, title, priority, due):
    """Add a new task"""
    store = ctx.obj["store"]
    task = store.add(title, int(priority), due)
    click.echo(f"✅ Added task #{task['id']}: {title}")

@cli.command("list")
@click.option("-s", "--sort", type=click.Choice(["priority","due","created"]), default="priority")
@click.option("--done", is_flag=True, help="Show completed tasks")
@click.pass_context
def list_tasks(ctx, sort, done):
    """List tasks"""
    store = ctx.obj["store"]
    tasks = store.list(show_done=done, sort_by=sort)
    render_table(tasks)

@cli.command()
@click.argument("task_id", type=int)
@click.pass_context
def done(ctx, task_id):
    """Mark task as completed"""
    store = ctx.obj["store"]
    store.complete(task_id)
    click.echo(f"✅ Task #{task_id} marked as done!")

@cli.command()
@click.pass_context
def stats(ctx):
    """Show task statistics"""
    store = ctx.obj["store"]
    render_stats(store.get_stats())

if __name__ == "__main__":
    cli()
