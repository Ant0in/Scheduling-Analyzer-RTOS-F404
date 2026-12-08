<!-- markdownlint-disable MD033 MD041 MD007 -->

<!-- pretty badges -->
<div align="center">
  <img src="https://img.shields.io/badge/Language-Python-blue" alt="Language Badge"/>
  <img src="https://img.shields.io/badge/Version-1.1-red" alt="Version Badge"/>
  <img src="https://img.shields.io/badge/License-MIT-dark_green.svg" alt="License Badge"/>
  <img src="https://img.shields.io/badge/School-ULB-yellow" alt="School Badge"/>
  <img src="https://github.com/Ant0in/Scheduling-Analyzer-RTOS-F404/actions/workflows/tests.yml/badge.svg" alt="Tests Badge"/>
</div>

# ⏱️ Real-Time Scheduling Project

This project is part of the **INFO-F404 course (ULB)**. It implements a **schedulability analysis tool** in `Python` for periodic real-time task sets on single-processor and multiprocessor systems.

The program combines **analytical schedulability tests** and **discrete-time simulation** to determine whether a task set is schedulable under a given scheduling algorithm.

Please refer to [**`res/assignment.pdf`**](res/assignment.pdf) or [**`res/report.pdf`**](res/report.pdf) for more information about the project and its mathematical foundations.

<div align="center">
  <img src="./res/schedule.png" alt="schedule_visualization" width="90%" style="margin-top: 15px;" />
  <p align="center"><b>Figure 1</b>: EDF scheduling on three processors using Worst Fit partitioning.</p>
</div>

## 📜 Features

- **Scheduling algorithms**: `Rate Monotonic (RM)`, `Deadline Monotonic (DM)` and `Earliest Deadline First (EDF)`.
- **Task models**: `synchronous` and `asynchronous` tasks with **implicit**, **constrained** or **arbitrary** deadlines.
- **Partitioning heuristics**: `First Fit`, `Next Fit`, `Best Fit` and `Worst Fit`.
- **Analytical schedulability tests**, including response-time analysis and processor demand analysis.
- Automatic computation of **feasibility intervals**.
- **Preemptive discrete-time simulation** with deadline miss detection.
- Graphical **schedule visualization** using `matplotlib`.
- Automated test suite containing **143 tests**.
- Pretty colours 🎨✨

## ⚙️ Installation

Make sure you have **Python 3** and `pip` installed on your system.

Install the dependencies from the root of the repository:

```sh
pip install -r requirements.txt
```

The scheduling engine itself only uses the **Python standard library**. External dependencies are used for visualization and automated testing.

## 🛠️ Usage

The program can be executed using the following syntax:

```css
python ./main.py <task_file> -a edf|rm|dm [-m <#cores>] [-h ff|bf|nf|wf] [-s du|iu]
```

```sh
python ./main.py <task_file> -a edf
```

### Command-line Arguments

| Argument | Description | Default |
| :--- | :--- | :--- |
| `task_file` | Path to the task set file | Required |
| `-a` | Scheduling algorithm (`edf`, `rm`, `dm`) | Required |
| `-m` | Number of processors | `1` |
| `-h` | Partitioning heuristic (`ff`, `nf`, `bf`, `wf`) | `ff` |
| `-s` | Utilization ordering (`du`, `iu`) | `du` |
| `--visualize` | Display the execution schedule | Disabled |
| `--duration` | Duration of the visualized schedule | Automatic |
| `--output` | Export the visualization to a file | None |
| `--help` | Display the help message | |
| `--version` | Display the current version | |

Tasks can be sorted by **decreasing utilization** (`du`) or **increasing utilization** (`iu`) before partitioning.

### Task File Format

Each line of the input file represents a task, with its parameters separated by semicolons:

```text
offset;wcet;deadline;period(;id)
```

For example, the following file describes three synchronous tasks with implicit deadlines:

```text
0;1;3;3
0;2;5;5
0;1;8;8
```

All parameters must be **integers**, except `id` which can be a string. `Offsets` must be non-negative, while `execution times`, `deadlines` and `periods` must be **strictly positive**.

### Examples

Check the schedulability of a task set using **EDF on one processor**:

```sh
python ./main.py tasks.txt -a edf
```

Use **RM on four processors** with Best Fit and decreasing utilization ordering:

```sh
python ./main.py tasks.txt -a rm -m 4 -h bf -s du
```

Use **DM on two processors** with Worst Fit and increasing utilization ordering:

```sh
python ./main.py tasks.txt -a dm -m 2 -h wf -s iu
```

### Exit Codes

The result of the schedulability analysis is communicated through the **exit code** of the program.

| Code | Description |
| :---: | :--- |
| `0` | The task set is schedulable. |
| `1` | The partitioning heuristic failed. |
| `2` | The task model or algorithm is unsupported. |
| `3` | The task set is analytically determined to be unschedulable. |
| `4` | A deadline miss was detected during simulation. |

Note that a failed partitioning heuristic does **not necessarily mean that no valid partition exists**.

## 🎨 Schedule Visualization

The program provides a graphical representation of the execution schedule on each processor.

To display the schedule, use the `--visualize` argument:

```sh
python ./main.py tasks.txt -a edf -m 3 -h wf --visualize
```

You can also specify a duration and export the resulting figure:

```sh
python ./main.py tasks.txt -a edf -m 3 -h wf --visualize --duration 30 --output schedule.png
```

The visualization includes:

- Task execution intervals and preemptions.
- Job releases and absolute deadlines.
- Idle periods.
- Deadline misses.
- Separate execution timelines for each processor.

The visualization duration is **independent of the feasibility interval** and does not affect the result of the schedulability analysis.

## 🧪 Testing

The project includes an automated test suite using `pytest`.

To run all tests:

```sh
python -m pytest tests/ -v
```

The test suite contains **143 tests** covering the data models, scheduling algorithms, analytical tests, feasibility intervals, partitioning heuristics, simulator and schedulability checker.

It also includes randomized differential tests comparing analytical results with simulation results.

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for more details.

## 🙏 Acknowledgements

This project was developed for the **`Real-Time Operating Systems`** course **`INFO—F404`** at the Université Libre de Bruxelles (ULB).

Special thanks to `Joël Goossens (ULB)` and `Attilio Discepoli (ULB)` for their guidance and support.
