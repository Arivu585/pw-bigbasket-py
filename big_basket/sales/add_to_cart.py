class Cart:
	def __init__(self,session):
		self.session = session
		if 'cart' not in session:
			session["cart"] = {}
			
	def addItem(self,item,image,qty):
		self.session["cart"][item.pid]={
			"pid":item.pid,
			"pname":item.pname,
			"price":item.price,
			"image":image.image,
			"qty":qty,
			"total":item.price*qty
		}
		self.session.modified = True
		return True
		
	def updateItem(self,pid,qty):
		price = self.session["cart"][pid]["price"]
		self.session["cart"][pid]["qty"] = qty
		self.session["cart"][pid]["total"] = int(qty) * price
		self.session.modified = True
		return True
	
	def getTotal(self):
		total = 0
		for row in self.session["cart"]:
			total += self.session["cart"][row]["total"]
		return total
		
	def getItems(self):
		return self.session["cart"]
		
	def removeItem(self,id):
		del self.session["cart"][str(id)]
		self.session.modified = True
		return True
		
	def clearCart(self):
		del self.session["cart"]