from time import perf_counter_ns, perf_counter
import os
import sys

class BenchmarkTimer:

    def __init__(self, fn1, fn2, samples=None, debug=False, day=0):
        self.fn1 = fn1
        self.fn2 = fn2
        if not callable(fn1) or not callable(fn2):
            raise TypeError(f"Expected a function, got fn1 {type(fn1)}, fn2 {type(fn2)}")
        
        self.benchmark_duration_part1 = 0
        self.benchmark_duration_part2 = 0
        self.answer_part1 = None
        self.answer_part2 = None
        self.debug_mode = debug
        self.day = day

        samples1 = 0
        if samples == None:
            start = perf_counter()

            while (perf_counter() - start) < 1:
                self.benchmark_duration_part1 += self.benchmark(fn1, 1)
                samples1 += 1 
        else: 
            samples1 = samples
            for _ in range(samples):
                self.benchmark_duration_part1 += self.benchmark(fn1, 1)

        samples2 = 0
        if samples == None:
            start = perf_counter()

            while (perf_counter() - start) < 1:
                self.benchmark_duration_part2 += self.benchmark(fn2, 2)
                samples2 += 1 
        else: 
            samples2 = samples
            for _ in range(samples):
                self.benchmark_duration_part2 += self.benchmark(fn2, 2)

        self.avg_part1 = self.benchmark_duration_part1 / samples1
        self.avg_part2 = self.benchmark_duration_part2 / samples2
        self.print(samples1, samples2)

    def print(self, samples1, samples2):
        print(f"Day {self.day}\n---")
        self.print_part(self.avg_part1, samples1, 1)
        self.print_part(self.avg_part2, samples2, 2)
        #print(f"\033[1m{answer}\033[0m {duration} ns")

    def print_part(self, dur, samples, part):
        duration_ms =  dur / 1e6
        duration_micro = dur / 1e3
        answer = self.answer_part1 if part == 1 else self.answer_part2

        if duration_ms > 1:
            print(f"Part {part}: \033[1m{answer}\033[0m {duration_ms:0.1f} ms @ {samples} Samples")
        else:
            print(f"Part {part}: \033[1m{answer}\033[0m {duration_micro:0.1f} μs @ {samples} Samples")

    def begin(self):
        self.start: float = perf_counter_ns()

    def end(self):
        return perf_counter_ns() - self.start

    def benchmark(self, fn, part):
        if not self.debug_mode:
            # turn off stdout
            f = open(os.devnull, 'w')
            sys.stdout = f

        self.begin()
        self.check_answer(fn(), part)
        time = self.end()

        # turn stdout back on
        if not self.debug_mode: 
            f.close()
            sys.stdout = sys.__stdout__

        return time 
    
    def check_answer(self, answer, part):
        if part == 1:
            if self.answer_part1 == None:
                self.answer_part1 = answer
            elif self.answer_part1 == answer:
                return
            else:
                raise ValueError(f"self.answer is {self.answer_part1} but got {answer}") 
        else:
            if self.answer_part2 == None:
                self.answer_part2 = answer
            elif self.answer_part2 == answer:
                return
            else:
                raise ValueError(f"self.answer is {self.answer_part2} but got {answer}")  
