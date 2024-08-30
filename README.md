# Project Deployment Instructions

## Requirements

- Node.js (version >= 14)
- npm (Node Package Manager)

## Steps to Deploy the Project

1. Clone the Repository:

   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Install Dependencies:

   ```bash
   npm install
   ```

3. dev the Project:

   ```bash
   npm run dev
   ```

   Open your browser and go to [http://localhost:3000](http://localhost:3000).

4. Deployment Commands:

   - Deploy to Green Server:
     ```bash
     bash deploy.sh dist
     ```
     Access it at [http://43.200.44.34:5555](http://43.200.44.34:5555)
   - Deploy to Production Server:
     ```bash
     bash deploy.sh prod
     ```
     Access it at [http://43.200.44.34/](http://43.200.44.34/)
