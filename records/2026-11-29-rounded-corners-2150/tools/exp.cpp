#include <QGuiApplication>
#include <QImage>
#include <QPainter>
#include <QPainterPath>
#include <cstdio>
int main(int c,char**v){QGuiApplication app(c,v);
 for(qreal dpr:{1.0,1.25}){
  QImage im(QSize(60,20)*dpr,QImage::Format_RGB32);im.setDevicePixelRatio(dpr);im.fill(QColor(42,42,42));
  QPainter p(&im);p.setRenderHint(QPainter::Antialiasing);
  p.setPen(QPen(QColor(104,104,104),1));p.setBrush(Qt::NoBrush);p.drawRoundedRect(QRectF(2,2,16,16).adjusted(.5,.5,-.5,-.5),6,6);
  QPainterPath ring;ring.setFillRule(Qt::OddEvenFill);ring.addRoundedRect(QRectF(22,2,16,16),6,6);ring.addRoundedRect(QRectF(23,3,14,14),5,5);
  p.setPen(Qt::NoPen);p.setBrush(QColor(104,104,104));p.drawPath(ring);
  p.end();
  printf("dpr %.2f\n",dpr);
  for(int y=0;y<int(10*dpr);++y){for(int x=0;x<int(10*dpr);++x)printf("%4d",qGray(im.pixel(x+int(2*dpr)-1,y+int(2*dpr)-1)));printf("   |");for(int x=0;x<int(10*dpr);++x)printf("%4d",qGray(im.pixel(x+int(22*dpr)-1,y+int(2*dpr)-1)));printf("\n");}
 }}
