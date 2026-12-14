module confidence(input logic clk,reset,match,observe,output logic [1:0] count,output logic confident);
always_ff @(posedge clk)if(reset)count<=0;else if(observe)begin if(match&&count!=3)count<=count+1'b1;else if(!match)count<=0;end
assign confident=count!=0;
endmodule
