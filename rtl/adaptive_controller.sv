module adaptive_controller(input logic clk,reset,window_valid,input logic [15:0] issued,useful,late,unused,input logic pressure_high,output logic [3:0] degree,distance);
logic [16:0] benefit;assign benefit={1'b0,useful}+{1'b0,late};
always_ff @(posedge clk)if(reset)begin degree<=2;distance<=1;end else if(window_valid)begin
if(pressure_high||(unused>=8&&benefit<unused))begin if(degree>1)degree<=degree-1'b1;end
else if(issued>=8&&5*benefit>=3*issued&&degree<8)degree<=degree+1'b1;
if(late>useful&&!pressure_high&&distance<8)distance<=distance+1'b1;else if(unused>useful&&distance>1)distance<=distance-1'b1;
end
endmodule
