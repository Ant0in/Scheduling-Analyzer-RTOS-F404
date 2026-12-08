

from typing import List, Optional
from src.models import TaskSet, SimulationResult, Task

import matplotlib.pyplot as plt

from matplotlib.axes import Axes
from matplotlib.ticker import MaxNLocator
from matplotlib.lines import Line2D
from matplotlib.patches import Patch


class ScheduleVisualizer:

    """A class for visualizing task schedules. Provies `plot` method to visualize the schedule of tasks on a processor."""

    @staticmethod
    def _plot_processor(ax: Axes, taskset: TaskSet, result: SimulationResult, processor_index: int) -> None:

        tasks: List[Task] = taskset.tasks
        end: int = result.end_time
        colors: plt.Colormap = plt.get_cmap('tab10')

        for i, task in enumerate(tasks):

            color: str = colors(i % 10)
            intervals = [
                (execution.start_time, execution.end_time - execution.start_time)
                for execution in result.execution_history
                if execution.job.task.id == task.id
            ]

            if intervals:
                ax.broken_barh(intervals, (i-.25, .5), facecolors=color)

            # plot job releases and deadlines
            release_time: int = task.offset

            while release_time < end:

                ax.annotate(
                    "",
                    xy=(release_time, i-.25),
                    xytext=(release_time, i-.45),
                    arrowprops=dict(arrowstyle="->", color=color)
                )

                deadline: int = release_time + task.deadline

                if deadline <= end:
                    ax.annotate(
                        "",
                        xy=(deadline, i+.25),
                        xytext=(deadline, i+.45),
                        arrowprops=dict(arrowstyle="->", color='black')
                    )

                release_time += task.period

            # plot missed deadlines
            if (result.missed_job is not None and result.missed_job.task.id == task.id):

                deadline: int = result.missed_job.absolute_deadline
                ax.scatter(deadline, i, color='red', marker='x', s=100, linewidths=3, zorder=10)
                ax.axvline(deadline, color='red', linestyle='--', alpha=0.7)

        ax.set_yticks(range(len(tasks)))
        ax.set_yticklabels([f"Task {task.id}" for task in tasks])
        ax.set_xlim(0, max(1, end))
        ax.set_ylim(-.5, max(.5, len(tasks)-.5))
        ax.invert_yaxis()

        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.grid(axis='x', linestyle='--', alpha=0.3)
        ax.set_axisbelow(True)

        status: str = "No Deadlines Missed" if result.schedulable else "Deadline Missed"
        ax.set_title(f"Processor {processor_index} - {status}")
        ax.set_xlabel("Time")

    @staticmethod
    def plot(tasksets: List[TaskSet], results: List[SimulationResult], output: Optional[str] = None) -> None:

        if not tasksets or len(tasksets) != len(results):
            raise ValueError("Tasksets and results must be non-empty and of the same length.")

        figure, axes = plt.subplots(
            nrows=len(tasksets),
            ncols=1,
            figsize=(14, max(3, sum(len(ts.tasks) + 1 for ts in tasksets))),
            squeeze=False
        )

        for i, (taskset, result) in enumerate(zip(tasksets, results)):
            ScheduleVisualizer._plot_processor(axes[i][0], taskset, result, i)

        figure.legend(
            handles=[
                Patch(facecolor='gray', label='Execution'),
                Line2D([], [], color='gray', marker=r'$\downarrow$', linestyle='None', markersize=12, label='Job Release'),
                Line2D([], [], color='black', marker=r'$\uparrow$', linestyle='None', markersize=12, label='Deadline'),
                Line2D([], [], color='red', marker='x', linestyle='None', markersize=10, label='Missed Deadline')
            ],
            loc='lower center',
            ncol=4,
            frameon=False
        )

        figure.tight_layout(rect=(0, .05, 1, 1))

        if output is not None:
            plt.savefig(output, bbox_inches='tight')
            plt.close(figure)
        else:
            plt.show()

