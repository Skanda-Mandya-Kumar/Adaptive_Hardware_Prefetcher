module tb_stride;
logic clk=0,reset=1,valid=0;logic [31:0] line=0;wire pv;wire [31:0] prediction;
always #5 clk=~clk;
stride_prefetcher dut(clk,reset,valid,line,pv,prediction);
task send(input integer x);begin @(negedge clk);valid=1;line=x;@(posedge clk);#1;end endtask
initial begin @(negedge clk);reset=0;send(8);send(10);send(12);if(!pv||prediction!=14)$fatal;send(9);if(pv)$fatal;$finish;end
endmodule
