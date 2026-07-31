# Stage 1 – build the Vite project
FROM node:22-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .

# รับค่า ARG จาก docker-compose
ARG VITE_API_BASE_URL
# แปลงเป็น ENV เพื่อให้ Vite มองเห็นตอนสั่ง build
ENV VITE_API_BASE_URL=$VITE_API_BASE_URL

RUN npm run build

# Stage 2 – serve with nginx
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
# (ดูหมายเหตุเรื่อง Nginx ด้านล่าง)
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]