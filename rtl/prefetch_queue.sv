module prefetch_queue #(parameter W=32,D=8)(input logic clk,reset,push,pop,input logic [W-1:0] line,output logic [W-1:0] head,output logic full,empty,duplicate);
logic [W-1:0] mem[0:D-1];integer count;
assign full=count==D;assign empty=count==0;assign head=mem[0];
always_comb begin duplicate=0;for(integer i=0;i<D;i++)if(i<count&&mem[i]==line)duplicate=1;end
wire take=pop&&!empty,put=push&&!duplicate&&(!full||take);
always_ff @(posedge clk)if(reset)count<=0;else begin
if(take)for(integer i=0;i<D-1;i++)mem[i]<=mem[i+1];
if(put)mem[count-(take?1:0)]<=line;
case({put,take})2'b10:count<=count+1;2'b01:count<=count-1;default:count<=count;endcase
end
endmodule
