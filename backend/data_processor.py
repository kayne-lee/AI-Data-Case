import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import asyncio
from pathlib import Path

class DataProcessor:
    def __init__(self):
        self.data_path = Path("../data")
        self.processed_data = {}
        
    async def load_all_data(self) -> Dict:
        """Load and process all datasets"""
        try:
            print("📊 Loading datasets...")
            
            # Load each dataset
            farm_prices = await self._load_farm_prices()
            chick_placements = await self._load_chick_placements()
            laying_chicks = await self._load_laying_chicks()
            egg_production = await self._load_egg_production()
            trade_flows = await self._load_trade_flows()
            
            # Process and clean data
            processed_data = {
                "farm_prices": farm_prices,
                "chick_placements": chick_placements,
                "laying_chicks": laying_chicks,
                "egg_production": egg_production,
                "trade_flows": trade_flows,
                "metadata": {
                    "last_updated": datetime.now().isoformat(),
                    "data_sources": [
                        "Canadian Farm Prices (2019-2025)",
                        "Chicken Poults Placement (2019-2025)",
                        "Laying Type Chick Placement (2019-2025)",
                        "Production Disposition Eggs (2019-2025)",
                        "Trade Flows (2019-2021)"
                    ]
                }
            }
            
            # Calculate derived metrics
            processed_data["derived_metrics"] = await self._calculate_derived_metrics(processed_data)
            
            self.processed_data = processed_data
            print("✅ Data loaded successfully!")
            return processed_data
            
        except Exception as e:
            print(f"❌ Error loading data: {str(e)}")
            raise
    
    async def _load_farm_prices(self) -> pd.DataFrame:
        """Load and process farm prices data"""
        df = pd.read_csv(self.data_path / "Canadian_Farm_Prices(2019-2025).csv", skiprows=8)
        
        # Clean column names
        df.columns = df.columns.str.strip().str.replace('"', '')
        
        # Filter for egg prices and feed costs
        egg_data = df[df['Farm products 2'].str.contains('Eggs in shell', na=False)]
        feed_data = df[df['Farm products 2'].isin(['Corn for grain', 'Soybeans', 'Wheat (except durum wheat)'])]
        
        # Process egg prices
        egg_prices = self._process_price_data(egg_data, 'Eggs in shell')
        
        # Process feed prices
        feed_prices = {}
        for feed_type in ['Corn for grain', 'Soybeans', 'Wheat (except durum wheat)']:
            feed_df = feed_data[feed_data['Farm products 2'] == feed_type]
            feed_prices[feed_type] = self._process_price_data(feed_df, feed_type)
        
        return {
            "egg_prices": egg_prices,
            "feed_prices": feed_prices,
            "raw_data": df
        }
    
    async def _load_chick_placements(self) -> pd.DataFrame:
        """Load and process chick placement data"""
        df = pd.read_csv(self.data_path / "Chicken_Poults_Placement(2019-2025).csv", skiprows=8)
        
        # Clean column names
        df.columns = df.columns.str.strip().str.replace('"', '')
        
        # Process chick placement data
        chick_data = {}
        for commodity in ['All chicks, total', 'Broilers, total', 'Pullets, total']:
            if commodity in df['Commodity'].values:
                commodity_df = df[df['Commodity'] == commodity]
                chick_data[commodity] = self._process_monthly_data(commodity_df)
        
        return {
            "chick_placements": chick_data,
            "raw_data": df
        }
    
    async def _load_laying_chicks(self) -> pd.DataFrame:
        """Load and process laying chick data"""
        df = pd.read_csv(self.data_path / "Laying_Type_Chick_Placement(2019-2025).csv", skiprows=8)
        
        # Clean column names
        df.columns = df.columns.str.strip().str.replace('"', '')
        
        # Process weekly data (convert to monthly)
        laying_data = self._process_weekly_to_monthly(df)
        
        return {
            "laying_chicks": laying_data,
            "raw_data": df
        }
    
    async def _load_egg_production(self) -> pd.DataFrame:
        """Load and process egg production data"""
        df = pd.read_csv(self.data_path / "Production_Disposition_Eggs(2019-2025).csv", skiprows=8)
        
        # Clean column names
        df.columns = df.columns.str.strip().str.replace('"', '')
        
        # Process production data
        production_data = {}
        for metric in ['Average number of layers  (x 1,000)', 'Production of eggs in shell  3  (x 1,000)']:
            if metric in df['Production and disposition'].values:
                metric_df = df[df['Production and disposition'] == metric]
                production_data[metric] = self._process_monthly_data(metric_df)
        
        return {
            "production": production_data,
            "raw_data": df
        }
    
    async def _load_trade_flows(self) -> pd.DataFrame:
        """Load and process trade flows data"""
        df = pd.read_csv(self.data_path / "Trade_Flows(2019-2021).csv", skiprows=8)
        
        # Clean column names
        df.columns = df.columns.str.strip().str.replace('"', '')
        
        # Process trade data
        trade_data = {}
        for flow_type in ['Interprovincial exports', 'Interprovincial imports', 'International exports', 'International imports']:
            flow_df = df[df['Trade flow detail'] == flow_type]
            trade_data[flow_type] = self._process_trade_data(flow_df)
        
        return {
            "trade_flows": trade_data,
            "raw_data": df
        }
    
    def _process_price_data(self, df: pd.DataFrame, product_name: str) -> Dict:
        """Process price data for a specific product"""
        # Get date columns (skip first few columns)
        date_columns = [col for col in df.columns if col not in ['Geography', 'Farm products 2']]
        
        processed_data = {}
        
        for _, row in df.iterrows():
            geography = row['Geography']
            if pd.isna(geography):
                continue
                
            prices = []
            dates = []
            
            for col in date_columns:
                if col in row and pd.notna(row[col]) and row[col] != '..':
                    try:
                        price = float(str(row[col]).replace(',', ''))
                        prices.append(price)
                        dates.append(col)
                    except (ValueError, TypeError):
                        continue
            
            if prices:
                processed_data[geography] = {
                    "prices": prices,
                    "dates": dates,
                    "product": product_name
                }
        
        return processed_data
    
    def _process_monthly_data(self, df: pd.DataFrame) -> Dict:
        """Process monthly data"""
        processed_data = {}
        
        for _, row in df.iterrows():
            geography = row['Geography']
            if pd.isna(geography):
                continue
                
            values = []
            dates = []
            
            for col in df.columns:
                if col not in ['Geography', 'Commodity', 'Production and disposition']:
                    if col in row and pd.notna(row[col]) and row[col] != '..':
                        try:
                            value = float(str(row[col]).replace(',', ''))
                            values.append(value)
                            dates.append(col)
                        except (ValueError, TypeError):
                            continue
            
            if values:
                processed_data[geography] = {
                    "values": values,
                    "dates": dates
                }
        
        return processed_data
    
    def _process_weekly_to_monthly(self, df: pd.DataFrame) -> Dict:
        """Convert weekly data to monthly aggregates"""
        processed_data = {}
        
        for _, row in df.iterrows():
            geography = row['Geography']
            if pd.isna(geography):
                continue
                
            values = []
            dates = []
            
            for col in df.columns:
                if col not in ['Geography', 'Chicks']:
                    if col in row and pd.notna(row[col]) and row[col] != '..':
                        try:
                            value = float(str(row[col]).replace(',', ''))
                            values.append(value)
                            dates.append(col)
                        except (ValueError, TypeError):
                            continue
            
            if values:
                # Convert weekly to monthly (sum values for each month)
                monthly_data = self._aggregate_weekly_to_monthly(values, dates)
                processed_data[geography] = monthly_data
        
        return processed_data
    
    def _aggregate_weekly_to_monthly(self, values: List[float], dates: List[str]) -> Dict:
        """Aggregate weekly values to monthly totals"""
        monthly_data = {}
        
        for i, date_str in enumerate(dates):
            try:
                # Parse date (assuming format like "June 8, 2019")
                date_obj = datetime.strptime(date_str, "%B %d, %Y")
                month_key = f"{date_obj.year}-{date_obj.month:02d}"
                
                if month_key not in monthly_data:
                    monthly_data[month_key] = []
                
                monthly_data[month_key].append(values[i])
            except ValueError:
                continue
        
        # Sum values for each month
        monthly_totals = {}
        for month, month_values in monthly_data.items():
            monthly_totals[month] = sum(month_values)
        
        return monthly_totals
    
    def _process_trade_data(self, df: pd.DataFrame) -> Dict:
        """Process trade flow data"""
        processed_data = {}
        
        for _, row in df.iterrows():
            geography = row['Geography']
            if pd.isna(geography):
                continue
                
            trade_data = {}
            for year in ['2019', '2020', '2021']:
                if year in row and pd.notna(row[year]) and row[year] != '..':
                    try:
                        value = float(str(row[year]).replace(',', ''))
                        trade_data[year] = value
                    except (ValueError, TypeError):
                        continue
            
            if trade_data:
                processed_data[geography] = trade_data
        
        return processed_data
    
    async def _calculate_derived_metrics(self, data: Dict) -> Dict:
        """Calculate derived metrics from raw data"""
        metrics = {}
        
        try:
            # Calculate feed cost ratios
            if "farm_prices" in data and "feed_prices" in data["farm_prices"]:
                metrics["feed_cost_ratios"] = self._calculate_feed_ratios(data["farm_prices"]["feed_prices"])
            
            # Calculate production efficiency
            if "egg_production" in data:
                metrics["production_efficiency"] = self._calculate_production_efficiency(data["egg_production"])
            
            # Calculate market volatility
            if "farm_prices" in data and "egg_prices" in data["farm_prices"]:
                metrics["price_volatility"] = self._calculate_price_volatility(data["farm_prices"]["egg_prices"])
            
            # Calculate seasonal patterns
            metrics["seasonal_patterns"] = self._calculate_seasonal_patterns(data)
            
        except Exception as e:
            print(f"Warning: Error calculating derived metrics: {str(e)}")
            metrics["error"] = str(e)
        
        return metrics
    
    def _calculate_feed_ratios(self, feed_prices: Dict) -> Dict:
        """Calculate feed cost ratios"""
        ratios = {}
        
        for geography in feed_prices:
            if geography not in ratios:
                ratios[geography] = {}
            
            # Calculate corn to soybean ratio
            if "Corn for grain" in feed_prices[geography] and "Soybeans" in feed_prices[geography]:
                corn_prices = feed_prices[geography]["Corn for grain"]["prices"]
                soy_prices = feed_prices[geography]["Soybeans"]["prices"]
                
                if corn_prices and soy_prices:
                    min_len = min(len(corn_prices), len(soy_prices))
                    ratios[geography]["corn_soy_ratio"] = [
                        corn_prices[i] / soy_prices[i] if soy_prices[i] != 0 else 0
                        for i in range(min_len)
                    ]
        
        return ratios
    
    def _calculate_production_efficiency(self, egg_production: Dict) -> Dict:
        """Calculate production efficiency metrics"""
        efficiency = {}
        
        if "production" in egg_production:
            production_data = egg_production["production"]
            
            for geography in production_data:
                if geography not in efficiency:
                    efficiency[geography] = {}
                
                # Calculate eggs per layer efficiency
                if "Average number of layers  (x 1,000)" in production_data[geography]:
                    layers = production_data[geography]["Average number of layers  (x 1,000)"]["values"]
                    if "Production of eggs in shell  3  (x 1,000)" in production_data[geography]:
                        eggs = production_data[geography]["Production of eggs in shell  3  (x 1,000)"]["values"]
                        
                        if layers and eggs:
                            min_len = min(len(layers), len(eggs))
                            efficiency[geography]["eggs_per_layer"] = [
                                eggs[i] / layers[i] if layers[i] != 0 else 0
                                for i in range(min_len)
                            ]
        
        return efficiency
    
    def _calculate_price_volatility(self, egg_prices: Dict) -> Dict:
        """Calculate price volatility metrics"""
        volatility = {}
        
        for geography in egg_prices:
            prices = egg_prices[geography]["prices"]
            if prices:
                prices_array = np.array(prices)
                volatility[geography] = {
                    "std_dev": float(np.std(prices_array)),
                    "cv": float(np.std(prices_array) / np.mean(prices_array)) if np.mean(prices_array) != 0 else 0,
                    "max_price": float(np.max(prices_array)),
                    "min_price": float(np.min(prices_array))
                }
        
        return volatility
    
    def _calculate_seasonal_patterns(self, data: Dict) -> Dict:
        """Calculate seasonal patterns in the data"""
        patterns = {}
        
        # This is a simplified version - in practice, you'd use more sophisticated seasonal analysis
        patterns["note"] = "Seasonal pattern analysis would require more detailed time series analysis"
        
        return patterns
    
    async def calculate_key_metrics(self) -> Dict:
        """Calculate key metrics for dashboard"""
        if not self.processed_data:
            return {"error": "No data loaded"}
        
        metrics = {
            "total_datasets": len(self.processed_data) - 1,  # Exclude metadata
            "last_updated": self.processed_data.get("metadata", {}).get("last_updated", "Unknown"),
            "data_quality": "High",
            "coverage_period": "2019-2025",
            "geographies": ["Quebec", "Ontario"]
        }
        
        return metrics
    
    async def analyze_trends(self) -> Dict:
        """Analyze market trends"""
        if not self.processed_data:
            return {"error": "No data loaded"}
        
        trends = {
            "price_trends": "Analyzing...",
            "production_trends": "Analyzing...",
            "market_volatility": "Analyzing...",
            "seasonal_patterns": "Analyzing..."
        }
        
        return trends
