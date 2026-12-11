from collections import Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        #process most freq chars first to fit the cooldowns/process other chars in betw
        #The earliest repeat is last_cycle + n + 1,
        #freq map
        # total = 0
        # counts = Counter(tasks)
        # last_run= {} #task to last cycle 

        #sort tasks by highest freq?
        
        task_counts = Counter(tasks) #counter for tasks
        max_frequency = max(task_counts.values()) #find key

        num_max_frequency_tasks = 0
        for count in task_counts.values():
            if count == max_frequency:
                num_max_frequency_tasks += 1 #go one at a time

        cooldown_blocks = max_frequency - 1 #cooldown gaps in between to be filled
        block_size = n + 1 #contains block and then add letter
        min_time = cooldown_blocks * block_size + num_max_frequency_tasks

        return max(len(tasks), min_time)