from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import uuid
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory data storage (replace with database for production)
# HACKATHON TIP: This structure is generic - rename "items" and add fields for your theme
items = [
    {
        "id": 1,
        "name": "Innovation Projects",
        "value": 85,
        "category": "Tech",
        "created_at": "2024-01-15"
    },
    {
        "id": 2,
        "name": "Team Collaboration", 
        "value": 92,
        "category": "Social",
        "created_at": "2024-01-16"
    },
    {
        "id": 3,
        "name": "Sustainability Goals",
        "value": 78,
        "category": "Environment", 
        "created_at": "2024-01-17"
    },
    {
        "id": 4,
        "name": "User Engagement",
        "value": 88,
        "category": "Product",
        "created_at": "2024-01-18"
    },
    {
        "id": 5,
        "name": "Market Growth",
        "value": 95,
        "category": "Business",
        "created_at": "2024-01-19"
    },
    {
        "id": 6,
        "name": "Code Quality",
        "value": 90,
        "category": "Tech",
        "created_at": "2024-01-20"
    }
]

# Helper function to find item by ID
def find_item_by_id(item_id):
    return next((item for item in items if item["id"] == item_id), None)

# Helper function to generate new ID
def generate_id():
    return max([item["id"] for item in items], default=0) + 1

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        "message": "Hackathon Backend API is running!",
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "GET /items": "Get all items",
            "POST /items": "Create new item",
            "PUT /items/<id>": "Update item",
            "DELETE /items/<id>": "Delete item"
        }
    })

@app.route('/items', methods=['GET'])
def get_items():
    """
    Get all items
    HACKATHON TIP: Add query parameters for filtering (e.g., ?category=Tech)
    """
    # Optional filtering by category
    category = request.args.get('category')
    if category:
        filtered_items = [item for item in items if item.get('category', '').lower() == category.lower()]
        return jsonify(filtered_items)
    
    return jsonify(items)

@app.route('/items', methods=['POST'])
def create_item():
    """
    Create a new item
    Expected JSON: {"name": "Item Name", "value": 85, "category": "Category"}
    """
    try:
        data = request.get_json()
        
        # Validation
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        if 'name' not in data or not data['name'].strip():
            return jsonify({"error": "Name is required"}), 400
            
        if 'value' not in data:
            return jsonify({"error": "Value is required"}), 400
            
        try:
            value = int(data['value'])
            if value < 0 or value > 100:
                return jsonify({"error": "Value must be between 0 and 100"}), 400
        except (ValueError, TypeError):
            return jsonify({"error": "Value must be a number"}), 400
        
        # Create new item
        new_item = {
            "id": generate_id(),
            "name": data['name'].strip(),
            "value": value,
            "category": data.get('category', 'General'),
            "created_at": datetime.now().strftime("%Y-%m-%d")
        }
        
        items.append(new_item)
        return jsonify(new_item), 201
        
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500

@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    """
    Update an existing item
    HACKATHON TIP: Add this for edit functionality in your dashboard
    """
    try:
        item = find_item_by_id(item_id)
        if not item:
            return jsonify({"error": "Item not found"}), 404
            
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        # Update fields if provided
        if 'name' in data and data['name'].strip():
            item['name'] = data['name'].strip()
            
        if 'value' in data:
            try:
                value = int(data['value'])
                if 0 <= value <= 100:
                    item['value'] = value
                else:
                    return jsonify({"error": "Value must be between 0 and 100"}), 400
            except (ValueError, TypeError):
                return jsonify({"error": "Value must be a number"}), 400
                
        if 'category' in data:
            item['category'] = data['category']
            
        return jsonify(item)
        
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """Delete an item by ID"""
    try:
        global items
        item = find_item_by_id(item_id)
        if not item:
            return jsonify({"error": "Item not found"}), 404
            
        items = [item for item in items if item["id"] != item_id]
        return jsonify({"message": "Item deleted successfully"}), 200
        
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """
    Get summary statistics
    HACKATHON TIP: Great for dashboard widgets and insights
    """
    try:
        if not items:
            return jsonify({
                "total_items": 0,
                "average_value": 0,
                "categories": [],
                "category_counts": {}
            })
        
        total_items = len(items)
        average_value = round(sum(item['value'] for item in items) / total_items, 1)
        categories = list(set(item['category'] for item in items))
        category_counts = {}
        
        for category in categories:
            category_counts[category] = len([item for item in items if item['category'] == category])
        
        return jsonify({
            "total_items": total_items,
            "average_value": average_value,
            "categories": categories,
            "category_counts": category_counts,
            "highest_value": max(item['value'] for item in items),
            "lowest_value": min(item['value'] for item in items)
        })
        
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500

# HACKATHON BONUS: Add a simple search endpoint
@app.route('/items/search', methods=['GET'])
def search_items():
    """
    Search items by name
    Usage: /items/search?q=innovation
    """
    try:
        query = request.args.get('q', '').lower()
        if not query:
            return jsonify([])
            
        matching_items = [
            item for item in items 
            if query in item['name'].lower() or query in item['category'].lower()
        ]
        
        return jsonify(matching_items)
        
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500

# HACKATHON BONUS: Bulk operations endpoint
@app.route('/items/bulk', methods=['POST'])
def bulk_create_items():
    """
    Create multiple items at once
    Expected JSON: {"items": [{"name": "...", "value": 85, "category": "..."}, ...]}
    """
    try:
        data = request.get_json()
        if not data or 'items' not in data:
            return jsonify({"error": "Items array required"}), 400
            
        created_items = []
        errors = []
        
        for i, item_data in enumerate(data['items']):
            try:
                # Validation for each item
                if 'name' not in item_data or not item_data['name'].strip():
                    errors.append(f"Item {i}: Name is required")
                    continue
                    
                if 'value' not in item_data:
                    errors.append(f"Item {i}: Value is required")
                    continue
                    
                value = int(item_data['value'])
                if value < 0 or value > 100:
                    errors.append(f"Item {i}: Value must be between 0 and 100")
                    continue
                
                # Create item
                new_item = {
                    "id": generate_id(),
                    "name": item_data['name'].strip(),
                    "value": value,
                    "category": item_data.get('category', 'General'),
                    "created_at": datetime.now().strftime("%Y-%m-%d")
                }
                
                items.append(new_item)
                created_items.append(new_item)
                
            except (ValueError, TypeError) as e:
                errors.append(f"Item {i}: Invalid data - {str(e)}")
                continue
        
        response = {
            "created": len(created_items),
            "items": created_items
        }
        
        if errors:
            response["errors"] = errors
            
        return jsonify(response), 201 if created_items else 400
        
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "Method not allowed"}), 405

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    print("🚀 Hackathon Backend Starting!")
    print("📊 API Endpoints:")
    print("   GET  /           - Health check")
    print("   GET  /items      - Get all items")
    print("   POST /items      - Create item")
    print("   PUT  /items/<id> - Update item")
    print("   DELETE /items/<id> - Delete item")
    print("   GET  /stats      - Get statistics")
    print("   GET  /items/search - Search items")
    print("   POST /items/bulk - Bulk create")
    print("\n🎯 HACKATHON TIPS:")
    print("   • Rename 'items' to match your theme (users, projects, etc.)")
    print("   • Add fields to the item model (description, image_url, etc.)")
    print("   • Customize categories for your domain")
    print("   • Add authentication if needed")
    print("   • Deploy to Render/Heroku for live demo")
    
    # For development - change to production settings for deployment
    app.run(debug=True, host='0.0.0.0', port=5000)