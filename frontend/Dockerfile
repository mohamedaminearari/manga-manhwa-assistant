FROM node:24

# Create app directory
WORKDIR /app

# Copy dependency files first
COPY package.json package-lock.json ./

# Install dependencies
RUN npm install

# Copy source code
COPY . .

# Expose dev server port
# React (CRA): 3000
# Vite: 5173
EXPOSE 5173

# Start frontend
CMD ["npm", "run", "dev"]