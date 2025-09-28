from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
	return '''
	<html>
		<head>
			<title>Gym Landing Page</title>
			<style>
				body { font-family: Arial, sans-serif; background: #f4f4f4; margin: 0; }
				.sidebar {
					position: fixed;
					left: 0;
					top: 0;
					width: 200px;
					height: 100%;
					background: #222;
					color: #fff;
					padding-top: 40px;
					box-shadow: 2px 0 8px rgba(0,0,0,0.1);
				}
				.sidebar a {
					display: block;
					color: #fff;
					padding: 15px 25px;
					text-decoration: none;
					font-size: 18px;
					transition: background 0.2s;
				}
				.sidebar a:hover {
					background: #007bff;
				}
				.container {
					margin-left: 220px;
					max-width: 600px;
					margin-top: 50px;
					background: #fff;
					padding: 30px;
					border-radius: 10px;
					box-shadow: 0 2px 8px rgba(0,0,0,0.1);
				}
				h1 { color: #2d2d2d; }
				.cta, .feature-btn {
					background: #007bff;
					color: #fff;
					padding: 10px 20px;
					border: none;
					border-radius: 5px;
					font-size: 18px;
					cursor: pointer;
					margin: 10px 5px 0 0;
				}
				.cta:hover, .feature-btn:hover { background: #0056b3; }
			</style>
		</head>
		<body>
			<div class="sidebar">
				<a href="#">Home</a>
				<a href="#about">About Us</a>
				<a href="#trainers">Trainers</a>
				<a href="#membership">Membership</a>
				<a href="#contact">Contact</a>
			</div>
			<div class="container">
				<h1>Welcome to FitLife Gym!</h1>
				<p>Your journey to a healthier life starts here. Join us for world-class equipment, expert trainers, and a motivating environment.</p>
				<button class="cta">Join Now</button>
				<button class="feature-btn">View Classes</button>
				<button class="feature-btn">Book a Trainer</button>
				<button class="feature-btn">Get Directions</button>
			</div>
		</body>
	</html>
	'''

if __name__ == '__main__':
	app.run(debug=True)
