class InvestmentCalculator:
    INVESTMENT_TYPES = {
        'Option1': {
            'name': 'Basic Savings Plan',
            'max_per_year': 20000,
            'min_monthly': 50,
            'min_initial': 0,
            'returns_range': (0.012, 0.024),
            'tax_rates': [(0, float('inf'), 0.0)],
            'monthly_fee': 0.0025
        },
        'Option2': {
            'name': 'Savings Plan Plus',
            'max_per_year': 30000,
            'min_monthly': 50,
            'min_initial': 300,
            'returns_range': (0.03, 0.055),
            'tax_rates': [(0, 12000, 0.0), (12000, float('inf'), 0.10)],
            'monthly_fee': 0.003
        },
        'Option3': {
            'name': 'Managed Stock Investments',
            'max_per_year': float('inf'),
            'min_monthly': 150,
            'min_initial': 1000,
            'returns_range': (0.04, 0.23),
            'tax_rates': [
                (0, 12000, 0.0),
                (12000, 40000, 0.10),
                (40000, float('inf'), 0.20)
            ],
            'monthly_fee': 0.013
        }
    }

    def calculate_investment(self, investment_type, initial_sum, monthly_investment, years):
        """Calculate investment returns for given period"""
        plan = self.INVESTMENT_TYPES[investment_type]

        # Validate inputs
        if initial_sum < plan['min_initial']:
            raise ValueError(f"Minimum initial investment for {plan['name']} is £{plan['min_initial']}")

        if monthly_investment < plan['min_monthly']:
            raise ValueError(f"Minimum monthly investment for {plan['name']} is £{plan['min_monthly']}")

        annual_investment = monthly_investment * 12
        if annual_investment > plan['max_per_year']:
            raise ValueError(f"Maximum annual investment for {plan['name']} is £{plan['max_per_year']}")

        # Calculate for 1, 5, and 10 years
        results = {}
        for period in [1, 5, 10]:
            if period <= years:
                results[period] = self._calculate_period(
                    plan, initial_sum, monthly_investment, period
                )

        return results

    def _calculate_period(self, plan, initial_sum, monthly_investment, years):
        """Calculate for a specific period"""
        total_invested = initial_sum + (monthly_investment * 12 * years)

        # Calculate minimum and maximum returns
        min_return = self._compound_interest(
            initial_sum, plan['returns_range'][0], monthly_investment, years
        )
        max_return = self._compound_interest(
            initial_sum, plan['returns_range'][1], monthly_investment, years
        )

        # Calculate fees
        total_fees = self._calculate_fees(
            initial_sum, plan['monthly_fee'], monthly_investment, years
        )

        # Calculate taxes
        min_tax = self._calculate_tax(min_return - total_invested, plan['tax_rates'])
        max_tax = self._calculate_tax(max_return - total_invested, plan['tax_rates'])

        return {
            'min_final_value': round(min_return, 2),
            'max_final_value': round(max_return, 2),
            'min_profit': round(min_return - total_invested, 2),
            'max_profit': round(max_return - total_invested, 2),
            'total_fees': round(total_fees, 2),
            'min_tax': round(min_tax, 2),
            'max_tax': round(max_tax, 2),
            'total_invested': round(total_invested, 2)
        }

    def _compound_interest(self, principal, rate, monthly_addition, years):
        """Calculate compound interest with monthly additions"""
        monthly_rate = rate / 12
        months = years * 12
        amount = principal

        for _ in range(months):
            amount = amount * (1 + monthly_rate) + monthly_addition

        return amount

    def _calculate_fees(self, initial_sum, monthly_fee, monthly_investment, years):
        """Calculate total fees"""
        months = years * 12
        total_fees = 0

        balance = initial_sum
        for _ in range(months):
            fee = balance * monthly_fee
            total_fees += fee
            balance = balance * (1 - monthly_fee) + monthly_investment

        return total_fees

    def _calculate_tax(self, profit, tax_rates):
        """Calculate tax based on profit"""
        tax = 0
        for min_profit, max_profit, rate in tax_rates:
            if profit > min_profit:
                taxable_amount = min(profit, max_profit) - min_profit
                tax += taxable_amount * rate
        return tax

    def recommend_investment(self, initial_sum, monthly_investment, risk_tolerance='medium'):
        """Recommend best investment plan based on parameters"""
        recommendations = []

        for plan_id, plan in self.INVESTMENT_TYPES.items():
            try:
                results = self.calculate_investment(plan_id, initial_sum, monthly_investment, 5)
                if 5 in results:
                    data = results[5]
                    score = self._calculate_score(data, risk_tolerance)
                    recommendations.append({
                        'plan': plan['name'],
                        'plan_id': plan_id,
                        'score': score,
                        'data': data
                    })
            except ValueError:
                continue

        # Sort by score
        recommendations.sort(key=lambda x: x['score'], reverse=True)
        return recommendations

    def _calculate_score(self, data, risk_tolerance):
        """Calculate recommendation score"""
        base_score = data['max_profit'] / 1000

        # Adjust for risk tolerance
        risk_adjustment = {
            'low': data['min_profit'] * 1.5,
            'medium': (data['min_profit'] + data['max_profit']) / 2,
            'high': data['max_profit'] * 1.2
        }

        return base_score + risk_adjustment.get(risk_tolerance, 0)