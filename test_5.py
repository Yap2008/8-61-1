import timeit

s1, s2, s3, s4, s5, s6, s7, s8, s9, s10 = "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"

def conct():
    return s1 + " " + s2 + " " + s3 + " " + s4 + " " + s5 + " " + s6 + " " + s7 + " " + s8 + " " + s9 + " " + s10

def form():
    return "{} {} {} {} {} {} {} {} {} {}".format(s1, s2, s3, s4, s5, s6, s7, s8, s9, s10)

def fstr():
    return f"{s1} {s2} {s3} {s4} {s5} {s6} {s7} {s8} {s9} {s10}"

times = 10000
exe_time_conct = timeit.timeit(stmt=conct, number=times)
exe_time_form = timeit.timeit(stmt=form, number=times)
exe_time_fstr = timeit.timeit(stmt=fstr, number=times)

print (f"{times} повторений")
print(f"конкатенация - {exe_time_conct:.6f} с")
print(f".format      - {exe_time_form:.6f} с")
print(f"f-строки     - {exe_time_fstr:.6f} с")