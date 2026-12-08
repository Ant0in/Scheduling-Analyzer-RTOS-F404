
from src.algorithms import SchedulingAlgorithmInterface
from src.models import TaskSet, Job, SimulationResult, Execution
from src.utils import generate_jobs

from typing import List, Dict


class Simulator:

    """
    A class that simulates the scheduling of a task set using a specified scheduling algorithm.\n
    The `simulate` method runs the simulation and returns a `SimulationResult` object containing the results of the simulation.
    """

    def __init__(self, taskset: TaskSet, algorithm: SchedulingAlgorithmInterface, end: int) -> None:

        self.taskset: TaskSet = taskset
        self.algorithm: SchedulingAlgorithmInterface = algorithm
        self.end: int = end

    def simulate(self) -> SimulationResult:

        ready_jobs: List[Job] = []
        completed_jobs: List[Job] = []
        execution_history: List[Execution] = []

        # generate jobs and group them by release time
        # we start at 0 to account for jobs released before interval.start, which may have deadlines within the interval
        jobs_by_release: Dict[int, List[Job]] = {}

        for job in generate_jobs(self.taskset, 0, self.end):
            jobs_by_release.setdefault(job.release_time, []).append(job)

        # now i simulate the scheduling from 0 to the end of the feasibility interval
        for current_time in range(0, self.end + 1):

            # release available jobs
            for job in jobs_by_release.get(current_time, []):
                ready_jobs.append(job)

            # check for missed deadlines
            for job in ready_jobs:
                
                if (job.absolute_deadline <= current_time and job.remaining_execution_time > 0):
                    return SimulationResult(
                        schedulable=False,
                        completed_jobs=completed_jobs,
                        missed_job=job,
                        end_time=current_time,
                        execution_history=execution_history
                    )

            # the interval end is a boundary, not an execution step
            if current_time == self.end:
                break

            # select and execute the highest priority job
            if ready_jobs:

                selected_job: Job = self.algorithm.assign_priority(ready_jobs)
                selected_job.remaining_execution_time -= 1

                # update history of execution
                if execution_history and execution_history[-1].job == selected_job and execution_history[-1].end_time == current_time:
                    execution_history[-1].end_time += 1
                else:
                    execution_history.append(Execution(job=selected_job, start_time=current_time, end_time=current_time + 1))

                # remove completed jobs from the ready queue (et = 0)
                if selected_job.remaining_execution_time == 0:
                    ready_jobs.remove(selected_job)
                    completed_jobs.append(selected_job)

        # reach here means no deadline was missed in the simulation
        return SimulationResult(
            schedulable=True,
            completed_jobs=completed_jobs,
            missed_job=None,
            execution_history=execution_history,
            end_time=self.end
        )

