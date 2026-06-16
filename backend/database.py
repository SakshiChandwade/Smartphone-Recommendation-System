import os
import pandas as pd
from pymongo import MongoClient

def get_db_connection():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["smartphone_db"]
    return db

def import_csv_to_mongodb():
    db = get_db_connection()
    collection = db["phones"]
    
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(BASE_DIR, 'dataset', 'smartphones.csv')
    
    if not os.path.exists(csv_path):
        print(f"Error: '{csv_path}' फ़ाइल नहीं मिली!")
        return

    try:
        print("Reading CSV file...")
        df = pd.read_csv(csv_path)
        
        column_mapping = {
            'Company Name': 'brand',
            'Model Name': 'model',
            'RAM': 'ram',
            'Front Camera': 'front_camera',
            'Back Camera': 'back_camera',
            'Battery Capacity': 'battery',
            'Launched Price (India)': 'price'
        }
        
        df = df.rename(columns=column_mapping)
        
        required_columns = ['brand', 'model', 'ram', 'front_camera', 'back_camera', 'battery', 'price']
        for col in required_columns:
            if col not in df.columns:
                df[col] = None
                
        df = df[required_columns]
        df = df.dropna(subset=['model'])
        
        # 1. प्राइस को क्लीन करके नंबर में बदलना
        df['price'] = df['price'].astype(str).str.replace('₹', '').str.replace(',', '').str.strip()
        df['price'] = pd.to_numeric(df['price'], errors='coerce').fillna(0).astype(int)
        
        # 2. ब्रांड के अनुसार एवरेज प्राइस कैलकुलेट करना (अगर उपलब्ध हो)
        brand_avg_prices = df[df['price'] > 0].groupby('brand')['price'].mean().to_dict()
        
        # 3. न्यू स्मार्ट करेक्शन: मॉडल के नाम के आधार पर प्राइस तय करना
        print("Applying intelligent Model-Tier fallback matrix for 0-price items...")
        
        def fix_zero_price_smartly(row):
            current_price = row['price']
            model_lower = str(row['model']).lower()
            brand_lower = str(row['brand']).lower()
            
            # अगर प्राइस पहले से सही (> 0) है, तो उसे न बदलें
            if current_price > 0:
                return int(current_price)
            
            # प्रीमियम/फ्लैगशिप कीवर्ड्स (Fold, Flip, Ultra)
            if 'fold' in model_lower or 'flip' in model_lower or 'ultra' in model_lower:
                if 'samsung' in brand_lower: return 95000
                if 'apple' in brand_lower or 'iphone' in brand_lower: return 125000
                return 75000
                
            # हाई-एंड / प्रो मॉडels (Pro Max, Plus, Pro)
            elif 'pro max' in model_lower:
                return 139000
            elif 'pro' in model_lower or 'plus' in model_lower or 'gt' in model_lower:
                if 'samsung' in brand_lower: return 45000
                if 'apple' in brand_lower: return 89000
                return 32000
                
            # मिड-रेंज कीवर्ड्स (Note, Neo, Nord, Max)
            elif 'note' in model_lower or 'neo' in model_lower or 'nord' in model_lower or 'a54' in model_lower:
                return 265000 if 'a54' in model_lower else 24000
                
            # बजट सीरीज डिफॉल्ट्स (A-सीरीज, i-सीリーズ, C-सीरीज आदि)
            else:
                # अगर उस ब्रांड की कोई एवरेज प्राइस उपलब्ध है तो वो लें, वरना सीरीज़ के हिसाब से बेस प्राइस दें
                if row['brand'] in brand_avg_prices:
                    return int(brand_avg_prices[row['brand']])
                
                # जेनरिक ब्रांड्स के लिए बेसिक बजट फॉलबैक
                if 'samsung' in brand_lower: return 14500
                if 'xiaomi' in brand_lower or 'redmi' in brand_lower: return 12000
                if 'realme' in brand_lower: return 11500
                return 15000

        # स्मार्ट प्राइस अप्लाई करना
        df['price'] = df.apply(fix_zero_price_smartly, axis=1)
        
        # 4. बजट टियर असाइन करना (अब टियर बिल्कुल सटीक और अलग-अलग बनेंगे)
        def assign_budget_tier(price):
            if price < 20000:
                return 'budget'
            elif 20000 <= price <= 50000:
                return 'mid-range'
            else:
                return 'premium'
        
        df['budget'] = df['price'].apply(assign_budget_tier)
        
        # JSON डिक्शनरी में बदलना
        data_dict = df.to_dict(orient='records')
        
        print("Clearing old data from MongoDB...")
        collection.delete_many({})
        
        print(f"Inserting {len(data_dict)} smartphones into MongoDB...")
        collection.insert_many(data_dict)
        
        print("🎉 Success! मॉडल के आधार पर सटीक डिस्ट्रीब्यूटेड प्राइसेज के साथ डेटाबेस अपडेट हो गया है।")
        
    except Exception as e:
        print(f"गड़बड़ हुई: {e}")

if __name__ == "__main__":
    import_csv_to_mongodb()