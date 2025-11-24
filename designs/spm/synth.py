import subprocess

def synthesize(verilog_file, top_module, out_netlist="synth.v"):
    yosys_script = f"""
    read_verilog {verilog_file}
    synth -top {top_module}
    write_verilog {out_netlist}
    """
    with open("run.ys", "w") as f:
        f.write(yosys_script)
    subprocess.run(["yosys", "-s", "run.ys"])

synthesize("my_design.v", "top")
