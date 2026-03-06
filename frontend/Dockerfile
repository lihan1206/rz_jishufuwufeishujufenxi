# Build stage
FROM node:20-alpine AS build-stage
WORKDIR /app

# 配置镜像源并安装依赖
RUN npm config set registry https://registry.npmmirror.com && \
    npm config set fetch-retry-maxtimeout 600000 && \
    npm config set fetch-retry-mintimeout 100000

COPY package*.json ./
# 启用 verbose 模式以便观察具体挂在哪个包上
RUN npm install --no-audit --no-fund --progress=false --prefer-offline --verbose

COPY . .
RUN npm run build

# Production stage
FROM nginx:alpine
COPY --from=build-stage /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
