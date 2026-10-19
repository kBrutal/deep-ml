def huber_loss(y_true, y_pred, delta=1.0):
	"""
	Compute the Huber Loss between true and predicted values.

	Args:
		y_true (float | list[float]): Ground truth values
		y_pred (float | list[float]): Predicted values
		delta (float): Transition threshold between MSE and MAE behavior

	Returns:
		float: Average Huber loss
	"""

	if isinstance(y_pred, float):
		if(abs(y_pred - y_true) <= delta):
			loss = 0.5*(y_true - y_pred)**2
		else:
			loss = delta*(abs(y_true - y_pred) - 0.5*delta)
		return loss
	
	sum_loss = 0
	for i in range(len(y_pred)):
		if(abs(y_pred[i] - y_true[i]) <= delta):
			loss = 0.5*(y_true[i] - y_pred[i])**2
			sum_loss+=loss
		else:
			loss = delta*(abs(y_true[i] - y_pred[i]) - 0.5*delta)
			sum_loss+=loss
		
	return sum_loss/len(y_pred)