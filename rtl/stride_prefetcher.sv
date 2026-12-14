module stride_prefetcher #(parameter W=32)(input logic clk,reset,valid,input logic [W-1:0] line,output logic predict_valid,output logic [W-1:0] prediction);
logic seen;logic [W-1:0] last;logic signed [W:0] stride,delta;logic signed [W+1:0] candidate;
always_comb begin delta=$signed({1'b0,line})-$signed({1'b0,last});candidate=$signed({2'b0,line})+delta;end
always_ff @(posedge clk)if(reset)begin seen<=0;last<=0;stride<=0;predict_valid<=0;prediction<=0;end else begin predict_valid<=0;if(valid)begin if(seen&&delta==stride&&delta!=0&&candidate>=0&&candidate<(64'd1<<W))begin prediction<=candidate[W-1:0];predict_valid<=1;end if(seen)stride<=delta;last<=line;seen<=1;end end
endmodule
