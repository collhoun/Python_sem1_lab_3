from src.sorts import heap_sort, quick_sort, radix_sort, bubble_sort, bucket_sort, counting_sort
from src.fib_and_fact import factorial, factorial_recursive, fibo, fibo_recursive
from src.generation_test_cases import nearly_sorted, rand_float_array, rand_int_array, reverse_sorted, many_duplicates
from src.stack_struct import Stack

SORT_FUNCS: dict = {'heap_sort': heap_sort,
                    'quick_sort': quick_sort,
                    'radix_sort': radix_sort,
                    'bubble_sort': bubble_sort,
                    'bucket_sort': bucket_sort,
                    'counting_sort': counting_sort}


FIB_AND_FACT_FUNCS: dict = {'factorial': factorial,
                            'factorial_recursive': factorial_recursive,
                            'fibo': fibo,
                            'fibo_recursive': fibo_recursive}

TEST_CASES_FUNCS: dict = {"nearly_sorted": nearly_sorted,
                          "rand_float_array": rand_float_array,
                          "rand_int_array": rand_int_array,
                          "reverse_sorted": reverse_sorted,
                          "many_duplicates": many_duplicates}

STACK_ACTIONS: dict = {"push": Stack.push,
                       "pop": Stack.pop,
                       "is_empty": Stack.is_empty,
                       "peek": Stack.peek,
                       "len": Stack.__len__,
                       "min": Stack.min}
