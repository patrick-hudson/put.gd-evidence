// Corner comparison for #2150: old Qt stroke, ring + circular arc, ring + squircle.
#include "ui/RoundedBox.h"
#include <QGuiApplication>
#include <QImage>
#include <QPainter>
#include <QFont>
using namespace putgd::Ui;
static void panel(QPainter& p,QRectF r,int mode,qreal radius,QColor fill,QColor stroke){
  if(mode==0){p.save();p.setRenderHint(QPainter::Antialiasing);p.setPen(QPen(stroke,1));p.setBrush(fill);p.drawRoundedRect(r.adjusted(.5,.5,-.5,-.5),radius,radius);p.restore();}
  else{
    // paintRoundedBox with a chosen smoothing: reimplement via roundedPath to vary the profile
    p.save();p.setRenderHint(QPainter::Antialiasing);p.setPen(Qt::NoPen);
    QRectF b=pixelSnapped(&p,r);qreal s=mode==1?0:cornerSmoothing;
    QPainterPath o=roundedPath(b,radius,AllCorners,s);p.setBrush(fill);p.drawPath(o);
    qreal sc=p.deviceTransform().m11();qreal w=std::max<qreal>(1,std::round(sc))/sc;
    QPainterPath ring=o;ring.addPath(roundedPath(b.adjusted(w,w,-w,-w),innerRadius(radius,w),AllCorners,s));ring.setFillRule(Qt::OddEvenFill);
    p.setBrush(stroke);p.drawPath(ring);p.restore();}
}
int main(int c,char**v){QGuiApplication app(c,v);
 const char* names[]={"old","arc","squircle"};
 for(int dark=0;dark<2;++dark)for(qreal dpr:{1.0,1.25,1.5,2.0}){
  QColor bg=dark?QColor(25,25,25):QColor(246,246,246),card=dark?QColor(32,32,32):QColor(255,255,255),cardB=dark?QColor(40,40,40):QColor(225,225,225);
  QColor ctl=dark?QColor(42,42,42):QColor(255,255,255),ctlB=dark?QColor(104,104,104):QColor(140,140,140);
  const int W=3*130+10,H=110;
  QImage im(QSize(W,H)*dpr,QImage::Format_RGB32);im.setDevicePixelRatio(dpr);im.fill(bg);
  QPainter p(&im);
  for(int m=0;m<3;++m){qreal x=10+m*130;
    panel(p,QRectF(x,10,120,90),m,10,card,cardB);
    panel(p,QRectF(x+10,20,40,36),m,6,ctl,ctlB);
    panel(p,QRectF(x+56,20,54,28),m,5,ctl,ctlB);
    panel(p,QRectF(x+10,64,100,26),m,4,ctl,ctlB);
    p.setPen(dark?Qt::white:Qt::black);QFont f;f.setPixelSize(9);p.setFont(f);p.drawText(QPointF(x+14,52),names[m]);}
  p.end();
  QImage big=im.scaled(im.size()*int(8/dpr+0.5),Qt::IgnoreAspectRatio,Qt::FastTransformation);
  im.save(QString("cmp-%1-%2.png").arg(dark?"dark":"light").arg(dpr));
  big.save(QString("cmp-%1-%2-zoom.png").arg(dark?"dark":"light").arg(dpr));
 }}
