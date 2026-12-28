class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = prices.size();
        int i = 0, j = i+1;
        int profit = 0;

        while(i<j && j<n){
            if(prices[i] > prices[j]) i = j;
            else profit = max(profit, prices[j]-prices[i]);
            j++;
        }

        return profit;
    }
};
