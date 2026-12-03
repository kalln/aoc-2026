from time import perf_counter_ns, perf_counter
import os
import sys

class BenchmarkTimer:

    def __init__(self, fn, samples=None, debug=False, prefix_str=""):
        self.fn = fn
        if not callable(fn):
            raise TypeError(f"Expected a function, got {type(fn)}")
        
        self.benchmark_duration = 0
        self.answer = None
        self.debug_mode = debug
        self.prefix_str = prefix_str


        if samples == None:
            samples = 0
            start = perf_counter()

            while (perf_counter() - start)< 1:
                self.benchmark_duration += self.benchmark(fn)
                samples += 1 
        else: 
            for _ in range(samples):
                self.benchmark_duration += self.benchmark(fn)

        self.avg = self.benchmark_duration / samples
        self.print(samples)

    def print(self, samples):
        duration_ms =  self.avg / 1e6
        duration_micro = self.avg / 1e3

        if duration_ms > 1:
            print(f"{self.prefix_str}\033[1m{self.answer}\033[0m {duration_ms:0.1f} @ {samples} Samples")
        else:
            print(f"{self.prefix_str}\033[1m{self.answer}\033[0m {duration_micro:0.1f} μs @ {samples} Samples")

        #print(f"\033[1m{answer}\033[0m {duration} ns")

    def begin(self):
        self.start: float = perf_counter_ns()

    def end(self):
        return perf_counter_ns() - self.start

    def benchmark(self, fn):
        if not self.debug_mode:
            # turn off stdout
            f = open(os.devnull, 'w')
            sys.stdout = f

        self.begin()
        self.check_answer(fn())
        time = self.end()

        # turn stdout back on
        if not self.debug_mode: 
            f.close()
            sys.stdout = sys.__stdout__

        return time
    
    def check_answer(self, answer):
        if self.answer == None:
            self.answer = answer
        elif self.answer == answer:
            return
        else:
           raise ValueError(f"self.answer is {self.answer} but got {answer}") 
